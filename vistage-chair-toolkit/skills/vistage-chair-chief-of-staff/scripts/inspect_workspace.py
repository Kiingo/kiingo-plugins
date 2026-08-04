#!/usr/bin/env python3
"""Read-only inventory for a filesystem Chair workspace or connector snapshot."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


CURRENT_SCHEMA_VERSION = "3"
BASELINE_FILES = (
    "START-HERE.md",
    "Dashboard.md",
    "System/Chair-Profile.md",
    "System/Boundaries.md",
    "System/Sources.md",
)
CONTRACT_FILES = (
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
STORAGE_FIELDS = (
    "Canonical residency",
    "Access mode",
    "Provider",
    "Root locator",
    "Workspace audience",
    "Access state",
    "Conflict signal",
    "Recovery method",
    "Scheduled-runtime access",
    "Last verified",
)


def frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end < 0:
        return {}
    values: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" not in line or line.startswith((" ", "\t")):
            continue
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip().strip("\"'")
    return values


def section_values(text: str, heading: str) -> dict[str, str]:
    section = re.search(
        rf"^##\s+{re.escape(heading)}\s*$\n(.*?)(?=^##\s+|\Z)",
        text,
        re.MULTILINE | re.DOTALL,
    )
    if not section:
        return {}
    values: dict[str, str] = {}
    for line in section.group(1).splitlines():
        match = re.match(r"^- ([^:]+):\s*(.*)$", line.strip())
        if match:
            values[match.group(1).strip()] = match.group(2).strip()
    return values


def configured(value: str | None) -> bool:
    return bool(
        value
        and "|" not in value
        and value.lower() not in {"unverified", "unknown", "tbd", "none"}
    )


def normalized_stem(path: Path) -> str:
    return re.sub(r"[^a-z0-9]+", "", path.stem.lower())


def inspect(target: Path) -> dict:
    target = target.expanduser().resolve()
    result = {
        "target": str(target),
        "backend_scope": "filesystem",
        "exists": target.exists(),
        "state": "absent",
        "access_state": "unverified",
        "top_level": [],
        "markdown_files": 0,
        "contract_files": {},
        "domain_indexes": {},
        "capabilities": {},
        "signals": [],
        "warnings": [],
        "critical_warnings": [],
        "storage": {},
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

    all_contract = BASELINE_FILES + CONTRACT_FILES + (LEGACY_PROFILE,)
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

    manifest_path = target / "System/Workspace-Manifest.md"
    manifest_schema = "missing"
    storage_values: dict[str, str] = {}
    if manifest_path.is_file():
        manifest_text = manifest_path.read_text(encoding="utf-8")
        manifest_schema = frontmatter(manifest_text).get("schema_version", "missing")
        storage_values = section_values(manifest_text, "Storage")
    missing_storage = [
        field for field in STORAGE_FIELDS if not configured(storage_values.get(field))
    ]
    result["storage"] = {
        "schema_version": manifest_schema,
        "fields": storage_values,
        "missing_required_fields": missing_storage,
    }
    result["access_state"] = storage_values.get("Access state", "unverified")
    result["capabilities"]["storage_manifest"] = (
        manifest_schema == CURRENT_SCHEMA_VERSION and not missing_storage
    )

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
    contract_ready = (
        baseline_ready
        and all((target / rel).is_file() for rel in CONTRACT_FILES)
        and all((target / rel).is_file() for rel in DOMAIN_INDEXES)
    )
    legacy_ready = baseline_ready and profile_ready and bool(names & CHAIR_DIRS)

    if manifest_schema == CURRENT_SCHEMA_VERSION:
        result["state"] = (
            "ready" if contract_ready and not missing_storage else "partial"
        )
    elif legacy_ready:
        result["state"] = "legacy_ready"
    else:
        result["state"] = "partial"
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--target",
        required=True,
        help="Filesystem Chair workspace root or materialized connector snapshot",
    )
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
