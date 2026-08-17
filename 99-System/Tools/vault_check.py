#!/usr/bin/env python3
"""Read-only structural QA for the Obsidian vault.

The checker deliberately reports findings instead of repairing them. It uses
only the Python standard library and a small frontmatter parser so it remains
usable even when PyYAML is not installed.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Dict, Iterable, List, Tuple


STATUS_VALUES = {"seed", "understood", "verified", "applied", "solid"}
LEARNING_VALUES = {
    "current",
    "next",
    "later",
    "completed",
    "parked",
    "reference",
}
WIKILINK_RE = re.compile(r"!??\[\[([^\]]+)\]\]")


def scalar(value: str) -> str:
    value = value.strip()
    if value.startswith(("\"", "'")) and value.endswith(value[0]):
        return value[1:-1]
    return value


def parse_frontmatter(text: str) -> Dict[str, str]:
    """Parse simple scalar frontmatter and ignore unsupported YAML safely."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    result: Dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        match = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if match:
            result[match.group(1)] = scalar(match.group(2))
    return result


def iter_markdown(root: Path) -> Iterable[Path]:
    yield from sorted(root.rglob("*.md"))


def read_note(path: Path) -> Tuple[str, Dict[str, str]]:
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        text = path.read_text(encoding="utf-8", errors="replace")
    return text, parse_frontmatter(text)


def rel(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def concept_files(root: Path) -> List[Path]:
    directory = root / "02-Concepts"
    return sorted(directory.rglob("*.md")) if directory.exists() else []


def target_keys(path: Path, root: Path) -> set[str]:
    relative = path.relative_to(root).with_suffix("").as_posix()
    return {relative, path.stem, path.name}


def build_link_index(root: Path) -> Dict[str, List[Path]]:
    index: Dict[str, List[Path]] = {}
    for path in list(iter_markdown(root)) + sorted(root.rglob("*.canvas")):
        for key in target_keys(path, root):
            index.setdefault(key, []).append(path)
    return index


def normalise_link(raw: str) -> str:
    value = raw.split("|", 1)[0].split("#", 1)[0].strip()
    if value.endswith(".md"):
        value = value[:-3]
    return value


def check_links(root: Path, index: Dict[str, List[Path]]) -> Tuple[List[str], List[str]]:
    missing: List[str] = []
    self_links: List[str] = []
    for path in iter_markdown(root):
        text, _ = read_note(path)
        for match in WIKILINK_RE.finditer(text):
            target = normalise_link(match.group(1))
            candidates = index.get(target, [])
            if not candidates and "/" in target:
                candidates = index.get(Path(target).name, [])
            if not candidates:
                missing.append(f"{rel(path, root)} -> [[{match.group(1)}]]")
            elif any(candidate.resolve() == path.resolve() for candidate in candidates):
                self_links.append(f"{rel(path, root)} -> [[{match.group(1)}]]")
    return missing, self_links


def check_canvases(root: Path) -> List[str]:
    findings: List[str] = []
    for path in sorted(root.rglob("*.canvas")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            findings.append(f"{rel(path, root)}: invalid JSON ({exc})")
            continue
        nodes = data.get("nodes", [])
        node_ids = {node.get("id") for node in nodes}
        if len(nodes) > 7:
            findings.append(f"{rel(path, root)}: {len(nodes)} nodes (>7 visual rule)")
        for edge in data.get("edges", []):
            if edge.get("fromNode") not in node_ids or edge.get("toNode") not in node_ids:
                findings.append(f"{rel(path, root)}: edge targets missing node")
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only Obsidian vault QA")
    parser.add_argument("vault", nargs="?", type=Path, help="vault root")
    args = parser.parse_args()
    root = (args.vault or Path(__file__).resolve().parents[2]).resolve()
    if not (root / "02-Concepts").exists():
        print(f"ERROR: not an All from Web vault: {root}")
        return 2

    concepts = concept_files(root)
    all_notes = list(iter_markdown(root))
    status_counts: Counter[str] = Counter()
    learning_counts: Counter[str] = Counter()
    invalid_status: List[str] = []
    invalid_learning: List[str] = []
    missing_learning: List[str] = []
    evidence_warnings: List[str] = []
    large_seed_notes: List[str] = []
    current: List[str] = []
    next_nodes: List[str] = []

    for path in concepts:
        text, meta = read_note(path)
        name = rel(path, root)
        status = meta.get("status", "")
        learning = meta.get("learning_state", "")
        if not status:
            invalid_status.append(f"{name}: missing status")
        elif status not in STATUS_VALUES:
            invalid_status.append(f"{name}: {status}")
        else:
            status_counts[status] += 1
        if not learning:
            missing_learning.append(name)
        elif learning not in LEARNING_VALUES:
            invalid_learning.append(f"{name}: {learning}")
        else:
            learning_counts[learning] += 1
            if learning == "current":
                current.append(name)
            if learning == "next":
                next_nodes.append(name)
        if status != "seed" and not re.search(r"证据|evidence", text, re.IGNORECASE):
            evidence_warnings.append(name)
        if status == "seed" and len(text.encode("utf-8")) > 8192:
            if not re.search(r"^##\s+(Core|Later|Reference)\s*$", text, re.MULTILINE):
                large_seed_notes.append(name)

    index = build_link_index(root)
    missing_links, self_links = check_links(root, index)
    canvas_findings = check_canvases(root)
    browser_state = ""
    url_state = ""
    for path in concepts:
        if path.stem in {"Browser", "URL"}:
            _, meta = read_note(path)
            if path.stem == "Browser":
                browser_state = meta.get("learning_state", "")
            else:
                url_state = meta.get("learning_state", "")

    print(f"Vault: {root}")
    print(f"Markdown files: {len(all_notes)}")
    print(f"Concept files: {len(concepts)}")
    print(f"Concept status counts: {dict(sorted(status_counts.items()))}")
    print(f"Concept learning_state counts: {dict(sorted(learning_counts.items()))}")
    print(f"Current: {current or ['<none>']} ({len(current)})")
    print(f"Next: {next_nodes or ['<none>']} ({len(next_nodes)})")
    print(f"Browser learning_state: {browser_state or '<missing>'}")
    print(f"URL learning_state: {url_state or '<missing>'}")
    print(f"Invalid status: {invalid_status or 'none'}")
    print(f"Invalid learning_state: {invalid_learning or 'none'}")
    print(f"Missing learning_state: {len(missing_learning)}")
    print(f"Evidence warnings: {evidence_warnings or 'none'}")
    print(f"Large seed without Core/Later/Reference: {large_seed_notes or 'none'}")
    print(f"Broken or unresolved links: {missing_links or 'none'}")
    print(f"Self-links: {self_links or 'none'}")
    print(f"Canvas findings: {canvas_findings or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
