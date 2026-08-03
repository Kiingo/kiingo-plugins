#!/usr/bin/env python3
"""Read-only inventory and contract-state signals for a Chair workspace."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


BASELINE_FILES = (
    "START-HERE.md",
    "Dashboard.md",
    "System/Chair-Profile.md",
    "System/Boundaries.md",
    "System/Sources.md",
)
V2_FILES = (
    "System/Workspace-Manifest.md",
    "System/Operating-Profile.md",
    "System/Voice-Profile.md",
    "System/Automation-Registry.md",
)
LEGACY_PROFILE = "System/Preferences.md"
DOMAIN_INDEXES = (
    "Groups/Index.md",
    "Members/Index.md",
    "Meetings/Index.md",
    "Commitments/Index.md",
    "Practice/Index.md",
    "ChairNet/Index.md",
    "Life/Index.md",
    "Sources/Index.md",
)
CHAIR_DIRS = {
    "Groups",
    "Members",
    "Meetings",
    "Commitments",
    "Practice",
    "ChairNet",
    "Life",
}


def normalized_stem(path: Path) -> str:
    return re.sub(r"[^a-z0-9]+", "", path.stem.lower())


def inspect(target: Path) -> dict:
    target = target.expanduser().resolve()
    result = {
        "target": str(target),
        "exists": target.exists(),
        "state": "absent",
        "top_level": [],
        "markdown_files": 0,
        "contract_files": {},
        "domain_indexes": {},
        "capabilities": {},
        "signals": [],
        "warnings": [],
        "critical_warnings": [],
    }
    if not target.exists():
        return result
    if not target.is_dir():
        result["state"] = "needs_repair"
        result["critical_warnings"].append("Target exists but is not a directory.")
        return result

    entries = sorted(target.iterdir(), key=lambda path: path.name.lower())
    result["top_level"] = [
        {"name": path.name, "kind": "directory" if path.is_dir() else "file"}
        for path in entries
    ]
    markdown = list(target.rglob("*.md"))
    result["markdown_files"] = len(markdown)

    all_contract = BASELINE_FILES + V2_FILES + (LEGACY_PROFILE,)
    result["contract_files"] = {rel: (target / rel).is_file() for rel in all_contract}
    result["domain_indexes"] = {rel: (target / rel).is_file() for rel in DOMAIN_INDEXES}
    result["capabilities"] = {
        "manifest": (target / "System/Workspace-Manifest.md").is_file(),
        "operating_profile": any(
            (target / rel).is_file()
            for rel in ("System/Operating-Profile.md", LEGACY_PROFILE)
        ),
        "voice_profile": (target / "System/Voice-Profile.md").is_file(),
        "automation_registry": (target / "System/Automation-Registry.md").is_file(),
        "writing_samples_directory": (target / "Sources/Writing-Samples").is_dir(),
    }

    names = {path.name for path in entries}
    if names & CHAIR_DIRS:
        result["signals"].append("Recognized Chair workspace domains are present.")
    if any(result["contract_files"].values()):
        result["signals"].append("One or more Chief of Staff operating files are present.")
    if markdown:
        result["signals"].append("Markdown material is present.")
    if result["contract_files"][LEGACY_PROFILE] and not result["contract_files"][
        "System/Operating-Profile.md"
    ]:
        result["signals"].append("System/Preferences.md is a legacy operating-profile equivalent.")

    conflict_files = [path for path in markdown if "conflict" in path.name.lower()]
    if conflict_files:
        result["warnings"].append(
            f"Found {len(conflict_files)} filename(s) containing 'conflict'."
        )

    entity_files = [
        path
        for path in markdown
        if path.name.lower() != "index.md"
        and any(part in {"Members", "Groups"} for part in path.relative_to(target).parts)
    ]
    by_identity: dict[tuple[str, str], list[str]] = {}
    for path in entity_files:
        rel = path.relative_to(target)
        domain = next(part for part in rel.parts if part in {"Members", "Groups"})
        stem = normalized_stem(path)
        if stem:
            by_identity.setdefault((domain, stem), []).append(str(rel))
    duplicates = [paths for paths in by_identity.values() if len(paths) > 1]
    if duplicates:
        result["critical_warnings"].append(
            f"Found {len(duplicates)} ambiguous member/group filename set(s)."
        )
        result["possible_duplicates"] = duplicates

    if not entries:
        result["state"] = "absent"
        return result
    if result["critical_warnings"]:
        result["state"] = "needs_repair"
        return result

    baseline_ready = all((target / rel).is_file() for rel in BASELINE_FILES)
    profile_ready = result["capabilities"]["operating_profile"]
    v2_ready = (
        baseline_ready
        and all((target / rel).is_file() for rel in V2_FILES)
        and all((target / rel).is_file() for rel in DOMAIN_INDEXES)
    )
    legacy_ready = baseline_ready and profile_ready and bool(names & CHAIR_DIRS)

    if v2_ready:
        result["state"] = "ready"
    elif legacy_ready:
        result["state"] = "legacy_ready"
    else:
        result["state"] = "partial"
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", required=True, help="Chair workspace root")
    parser.add_argument("--json", action="store_true", help="Emit JSON")
    args = parser.parse_args()
    result = inspect(Path(args.target))
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Target: {result['target']}")
        print(f"State: {result['state']}")
        print(f"Markdown files: {result['markdown_files']}")
        for item in result["top_level"]:
            print(f"- {item['kind']}: {item['name']}")
        for warning in result["warnings"]:
            print(f"WARNING: {warning}")
        for warning in result["critical_warnings"]:
            print(f"CRITICAL: {warning}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
