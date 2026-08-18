#!/usr/bin/env python3
"""Read-only structural validator for the All from Web Obsidian vault.

ERROR findings violate a machine-checkable invariant and return exit code 1.
WARNING findings are review candidates such as legacy links or template
pollution. The validator never writes to the vault.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple


STATUS_VALUES = {"seed", "understood", "verified", "applied", "solid"}
LEARNING_VALUES = {
    "current",
    "next",
    "later",
    "completed",
    "parked",
    "reference",
}
TYPE_VALUES = {
    "concept",
    "home",
    "dashboard",
    "path",
    "moc",
    "map",
    "glossary",
    "source",
    "system-spec",
    "audit",
}
WIKILINK_RE = re.compile(r"!??\[\[([^\]]+)\]\]")
STAGE_CANVAS_RE = re.compile(r"^Stage-(\d{2})-.*\.canvas$")


def scalar(value: str) -> str:
    value = value.strip()
    if value.startswith(("\"", "'")) and value.endswith(value[0]):
        return value[1:-1]
    return value


def parse_frontmatter(text: str) -> Dict[str, str]:
    """Parse simple scalar frontmatter without requiring PyYAML."""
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


def stage_value(meta: Dict[str, str]) -> Optional[int]:
    value = meta.get("stage", "").strip()
    if not value:
        return None
    try:
        return int(value)
    except ValueError:
        return -1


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


def without_fenced_code(text: str) -> str:
    """Remove fenced code blocks so examples are not treated as navigation."""
    kept: List[str] = []
    fenced = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            fenced = not fenced
            continue
        if not fenced:
            kept.append(line)
    return "\n".join(kept)


def check_links(root: Path, index: Dict[str, List[Path]]) -> Tuple[List[str], List[str]]:
    missing: List[str] = []
    self_links: List[str] = []
    for path in iter_markdown(root):
        text, _ = read_note(path)
        for match in WIKILINK_RE.finditer(without_fenced_code(text)):
            target = normalise_link(match.group(1))
            candidates = index.get(target, [])
            if not candidates and "/" in target:
                candidates = index.get(Path(target).name, [])
            if not candidates:
                missing.append(f"{rel(path, root)} -> [[{match.group(1)}]]")
            elif any(candidate.resolve() == path.resolve() for candidate in candidates):
                self_links.append(f"{rel(path, root)} -> [[{match.group(1)}]]")
    return missing, self_links


def check_canvases(root: Path, errors: List[str], warnings: List[str]) -> None:
    for path in sorted(root.rglob("*.canvas")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            errors.append(f"{rel(path, root)}: invalid JSON ({exc})")
            continue
        nodes = data.get("nodes")
        edges = data.get("edges")
        if not isinstance(nodes, list) or not isinstance(edges, list):
            errors.append(f"{rel(path, root)}: nodes/edges must be arrays")
            continue
        node_ids = {node.get("id") for node in nodes if isinstance(node, dict)}
        for edge in edges:
            if not isinstance(edge, dict):
                errors.append(f"{rel(path, root)}: edge is not an object")
                continue
            if edge.get("fromNode") not in node_ids or edge.get("toNode") not in node_ids:
                errors.append(f"{rel(path, root)}: edge targets missing node")
        if len(nodes) > 7:
            if path.name == "Web-System.canvas":
                warnings.append(f"{rel(path, root)}: System Map has {len(nodes)} nodes (>7 allowed for system maps)")
            else:
                errors.append(f"{rel(path, root)}: Teaching Canvas has {len(nodes)} nodes (>7)")


def load_state(root: Path, errors: List[str]) -> Optional[Dict[str, object]]:
    path = root / "99-System/State/learning-state.json"
    if not path.exists():
        errors.append(f"{rel(path, root)}: state source is missing")
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        errors.append(f"{rel(path, root)}: invalid JSON ({exc})")
        return None
    if not isinstance(data, dict):
        errors.append(f"{rel(path, root)}: state source must be an object")
        return None
    required = {"track", "stage", "current", "next", "last_updated", "evidence_required_for_advance"}
    missing = sorted(required - set(data))
    if missing:
        errors.append(f"{rel(path, root)}: missing keys {missing}")
    if type(data.get("stage")) is not int:
        errors.append(f"{rel(path, root)}: stage must be an integer")
    for key in ("track", "current", "next", "last_updated"):
        if not isinstance(data.get(key), str) or not str(data.get(key)).strip():
            errors.append(f"{rel(path, root)}: {key} must be a non-empty string")
    if not isinstance(data.get("evidence_required_for_advance"), bool):
        errors.append(f"{rel(path, root)}: evidence_required_for_advance must be boolean")
    return data


def find_concept(concepts: List[Path], name: str) -> List[Path]:
    return [path for path in concepts if path.stem == name]


def check_state_alignment(
    root: Path,
    concepts: List[Path],
    state: Optional[Dict[str, object]],
    errors: List[str],
    warnings: List[str],
) -> None:
    if state is None:
        return
    track = str(state.get("track", ""))
    stage = state.get("stage")
    valid_stage = type(stage) is int
    for key, expected_learning in (("current", "current"), ("next", "next")):
        name = str(state.get(key, ""))
        matches = find_concept(concepts, name)
        if len(matches) != 1:
            errors.append(f"state {key}={name!r} must resolve to exactly one Concept")
            continue
        _, meta = read_note(matches[0])
        if meta.get("learning_state") != expected_learning:
            errors.append(f"{rel(matches[0], root)}: state {key} disagrees with learning_state")
        if meta.get("track") != track:
            errors.append(f"{rel(matches[0], root)}: state {key} disagrees with track")
        if valid_stage and stage_value(meta) != stage:
            errors.append(f"{rel(matches[0], root)}: state {key} disagrees with stage")
    if state.get("current") == state.get("next"):
        errors.append("state current and next must be different Concepts")

    display_files = [
        root / "00-Home/Start-Here.md",
        root / "00-Home/Current-Stage.md",
        root / "00-Home/Learning-Path.md",
    ]
    display_fields = {
        "current": "current_concept",
        "next": "next_concept",
        "track": "track",
        "stage": "stage",
    }
    for path in display_files:
        if not path.exists():
            warnings.append(f"{rel(path, root)}: state display file is missing")
            continue
        _, meta = read_note(path)
        for key in ("current", "next", "track"):
            field = display_fields[key]
            expected = state.get(key)
            actual = meta.get(field)
            if actual != expected:
                errors.append(
                    f"{rel(path, root)}: {field}={actual!r} disagrees with state {key}={expected!r}"
                )
        if valid_stage:
            actual_stage = stage_value(meta)
            if actual_stage != stage:
                errors.append(
                    f"{rel(path, root)}: stage={actual_stage!r} disagrees with state stage={stage!r}"
                )

    if not valid_stage:
        return

    expected_canvas = f"Stage-{stage:02d}-"
    canvases = [
        path for path in sorted((root / "00-Home/Maps").glob("*.canvas"))
        if path.name.startswith(expected_canvas)
    ] if isinstance(stage, int) else []
    if not canvases:
        errors.append(f"no Stage Canvas found for stage {stage}")
    else:
        path = canvases[0]
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            node_texts = [
                str(node.get("text", ""))
                for node in data.get("nodes", [])
                if isinstance(node, dict)
            ]
            markers = {"current": "[current]", "next": "[next]"}
            for key, marker in markers.items():
                name = str(state.get(key, ""))
                if not any(name in node_text and marker in node_text for node_text in node_texts):
                    errors.append(
                        f"{rel(path, root)}: no node marks state {key}={name} with {marker}"
                    )
        except (OSError, UnicodeDecodeError, json.JSONDecodeError):
            pass


def check_concepts(
    root: Path,
    concepts: List[Path],
    errors: List[str],
    warnings: List[str],
) -> Tuple[Counter[str], Counter[str], List[str], List[str], List[str]]:
    status_counts: Counter[str] = Counter()
    learning_counts: Counter[str] = Counter()
    current: List[str] = []
    next_nodes: List[str] = []
    evidence_warnings: List[str] = []
    by_track: Dict[str, Dict[str, List[str]]] = defaultdict(lambda: {"current": [], "next": []})

    for path in concepts:
        text, meta = read_note(path)
        name = rel(path, root)
        status = meta.get("status", "")
        learning = meta.get("learning_state", "")
        if not status:
            errors.append(f"{name}: missing status")
        elif status not in STATUS_VALUES:
            errors.append(f"{name}: invalid status {status!r}")
        else:
            status_counts[status] += 1
        if not learning:
            errors.append(f"{name}: missing learning_state")
        elif learning not in LEARNING_VALUES:
            errors.append(f"{name}: invalid learning_state {learning!r}")
        else:
            learning_counts[learning] += 1
            if learning == "current":
                current.append(name)
            if learning == "next":
                next_nodes.append(name)
            track = meta.get("track", "").strip()
            if learning in {"current", "next"}:
                if not track:
                    errors.append(f"{name}: current/next Concept is missing track")
                else:
                    by_track[track][learning].append(name)
        stage = stage_value(meta)
        if stage == -1:
            errors.append(f"{name}: stage must be an integer")
        if learning == "completed" and status == "seed":
            errors.append(f"{name}: completed cannot coexist with seed")
        if not meta.get("track"):
            warnings.append(f"{name}: missing track")
        if stage is None:
            warnings.append(f"{name}: missing stage")
        if status != "seed" and not re.search(r"证据|evidence", text, re.IGNORECASE):
            evidence_warnings.append(name)
        if status == "seed" and len(text.encode("utf-8")) > 8192:
            if not re.search(r"^##\s+(Core|Later|Reference)\s*$", text, re.MULTILINE):
                warnings.append(f"{name}: large seed lacks Core/Later/Reference")

    for track, states in sorted(by_track.items()):
        for learning in ("current", "next"):
            if len(states[learning]) > 1:
                errors.append(f"track {track}: {learning} count is {len(states[learning])} (>1)")
    return status_counts, learning_counts, current, next_nodes, evidence_warnings


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only Obsidian vault validator")
    parser.add_argument("vault", nargs="?", type=Path, help="vault root")
    args = parser.parse_args()
    root = (args.vault or Path(__file__).resolve().parents[2]).resolve()
    if not (root / "02-Concepts").exists():
        print(f"ERROR: not an All from Web vault: {root}")
        return 2

    errors: List[str] = []
    warnings: List[str] = []
    infos: List[str] = []
    concepts = concept_files(root)
    all_notes = list(iter_markdown(root))

    for path in all_notes:
        _, meta = read_note(path)
        declared_type = meta.get("type", "")
        if declared_type and declared_type not in TYPE_VALUES:
            errors.append(f"{rel(path, root)}: invalid type {declared_type!r}")

    status_counts, learning_counts, current, next_nodes, evidence_warnings = check_concepts(
        root, concepts, errors, warnings
    )
    state = load_state(root, errors)
    check_state_alignment(root, concepts, state, errors, warnings)
    index = build_link_index(root)
    missing_links, self_links = check_links(root, index)
    if missing_links:
        warnings.append(f"broken or unresolved links: {len(missing_links)}")
    if self_links:
        warnings.append(f"self-links: {len(self_links)}")
    check_canvases(root, errors, warnings)

    if state:
        infos.append(
            f"state source: track={state.get('track')} stage={state.get('stage')} "
            f"current={state.get('current')} next={state.get('next')}"
        )
    infos.append(f"Markdown files: {len(all_notes)}")
    infos.append(f"Concept files: {len(concepts)}")
    infos.append(f"Concept status counts: {dict(sorted(status_counts.items()))}")
    infos.append(f"Concept learning_state counts: {dict(sorted(learning_counts.items()))}")
    infos.append(f"Current: {current or ['<none>']} ({len(current)})")
    infos.append(f"Next: {next_nodes or ['<none>']} ({len(next_nodes)})")
    infos.append(f"Evidence warnings: {evidence_warnings or 'none'}")

    print(f"Vault: {root}")
    for message in infos:
        print(f"INFO: {message}")
    print(f"ERROR count: {len(errors)}")
    for message in errors:
        print(f"ERROR: {message}")
    print(f"WARNING count: {len(warnings)}")
    for message in warnings:
        print(f"WARNING: {message}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
