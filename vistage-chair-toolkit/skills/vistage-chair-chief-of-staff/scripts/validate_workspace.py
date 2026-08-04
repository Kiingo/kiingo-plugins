#!/usr/bin/env python3
"""Validate a filesystem Chair workspace or materialized connector snapshot."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


CURRENT_SCHEMA_VERSION = "3"
BASELINE_FILE_GROUPS = (
    ("AGENTS.md",),
    ("CLAUDE.md",),
    ("START-HERE.md",),
    ("Dashboard.md",),
    ("System/Chair-Profile.md",),
    ("System/Operating-Profile.md", "System/Preferences.md"),
    ("System/Boundaries.md",),
    ("System/Sources.md",),
    ("System/Learning-Agenda.md",),
    ("System/Opportunity-Backlog.md",),
    ("System/Brain-Health.md",),
)
CONTRACT_FILES = (
    "System/Workspace-Manifest.md",
    "System/Operating-Profile.md",
    "System/Voice-Profile.md",
    "System/Automation-Registry.md",
)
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
AUTOMATION_FIELDS = (
    "Status",
    "Purpose",
    "Success signal",
    "Owner",
    "Trigger or cadence",
    "Timezone",
    "Quiet hours",
    "Authorized inputs",
    "Authoritative sources",
    "Access class",
    "Dependency scope",
    "Canonical workspace backend",
    "Required capabilities",
    "Authentication dependencies",
    "Access fallback",
    "Output location",
    "Retention",
    "Notification threshold",
    "Notification destination",
    "Approval level",
    "Prohibited actions",
    "Scheduler identifier",
    "Last successful run",
    "Next expected run",
    "Failure state",
    "Last reviewed",
)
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
STORAGE_ENUMS = {
    "Canonical residency": {"local", "cloud"},
    "Access mode": {"filesystem", "connector"},
    "Access state": {
        "reachable",
        "read_only",
        "authentication_required",
        "unreachable",
        "conflicted",
    },
}
WIKI_LINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")
MARKDOWN_LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
AUTOMATION_SECTION = re.compile(
    r"^###\s+(.+?)\s*$\n(.*?)(?=^###\s+|\Z)", re.MULTILINE | re.DOTALL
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
        values[key.strip()] = value.strip().strip('"\'')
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


def wiki_index(markdown: list[Path], target: Path) -> dict[str, list[Path]]:
    index: dict[str, list[Path]] = {}
    for path in markdown:
        rel_no_suffix = path.relative_to(target).with_suffix("")
        keys = {path.stem.lower(), str(rel_no_suffix).replace("\\", "/").lower()}
        for key in keys:
            index.setdefault(key, []).append(path)
    return index


def automation_findings(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    findings = []
    text = path.read_text(encoding="utf-8")
    for title, body in AUTOMATION_SECTION.findall(text):
        if "OPERATION-ID" in title:
            continue
        values = {}
        for line in body.splitlines():
            match = re.match(r"^- ([^:]+):\s*(.*)$", line.strip())
            if match:
                values[match.group(1)] = match.group(2).strip()
        if values.get("Status", "").lower() != "enabled":
            continue
        missing = [field for field in AUTOMATION_FIELDS if not values.get(field)]
        if missing:
            findings.append({"operation": title, "missing_enabled_fields": missing})
    return findings


def validate(target: Path) -> dict:
    target = target.expanduser().resolve()
    result = {
        "target": str(target),
        "backend_scope": "filesystem",
        "valid": False,
        "contract_state": "partial",
        "storage": {},
        "errors": [],
        "warnings": [],
        "stats": {},
    }
    if not target.is_dir():
        result["errors"].append("Target is not an existing directory.")
        return result

    markdown = sorted(target.rglob("*.md"))
    result["stats"]["markdown_files"] = len(markdown)

    missing_groups = [
        list(options)
        for options in BASELINE_FILE_GROUPS
        if not any((target / rel).is_file() for rel in options)
    ]
    if missing_groups:
        result["errors"].append({"missing_required_file_groups": missing_groups})

    missing_contract = [rel for rel in CONTRACT_FILES if not (target / rel).is_file()]
    missing_indexes = [rel for rel in DOMAIN_INDEXES if not (target / rel).is_file()]
    if missing_contract:
        result["warnings"].append(
            {"missing_current_operating_files": missing_contract}
        )
    if missing_indexes:
        result["warnings"].append({"missing_domain_indexes": missing_indexes})

    for adapter in ("AGENTS.md", "CLAUDE.md"):
        path = target / adapter
        if path.is_file() and "START-HERE.md" not in path.read_text(encoding="utf-8"):
            result["warnings"].append(f"{adapter} does not point to START-HERE.md.")

    manifest = target / "System/Workspace-Manifest.md"
    manifest_schema = "missing"
    storage_missing = list(STORAGE_FIELDS)
    storage_invalid: dict[str, str] = {}
    if manifest.is_file():
        manifest_text = manifest.read_text(encoding="utf-8")
        metadata = frontmatter(manifest_text)
        manifest_schema = metadata.get("schema_version", "missing")
        storage = section_values(manifest_text, "Storage")
        storage_missing = [
            field for field in STORAGE_FIELDS if not configured(storage.get(field))
        ]
        storage_invalid = {
            field: storage[field]
            for field, allowed in STORAGE_ENUMS.items()
            if configured(storage.get(field)) and storage[field].lower() not in allowed
        }
        result["storage"] = {
            "schema_version": manifest_schema,
            "fields": storage,
            "missing_required_fields": storage_missing,
            "invalid_enum_fields": storage_invalid,
        }
        if manifest_schema == CURRENT_SCHEMA_VERSION and storage_missing:
            result["errors"].append(
                {"workspace_storage_contract": {"missing": storage_missing}}
            )
        if manifest_schema == CURRENT_SCHEMA_VERSION and storage_invalid:
            result["errors"].append(
                {"workspace_storage_contract": {"invalid": storage_invalid}}
            )
        elif manifest_schema == "2":
            result["warnings"].append(
                {"legacy_workspace_manifest_schema": manifest_schema}
            )
        elif manifest_schema != CURRENT_SCHEMA_VERSION:
            result["errors"].append(
                {"unsupported_workspace_manifest_schema": manifest_schema}
            )

    index = wiki_index(markdown, target)
    broken = []
    ambiguous = []
    metadata_warnings = []
    for path in markdown:
        text = path.read_text(encoding="utf-8")
        rel_source = str(path.relative_to(target))
        for target_text in WIKI_LINK.findall(text):
            key = target_text.strip().replace("\\", "/").removesuffix(".md").lower()
            matches = index.get(key, [])
            if not matches:
                broken.append({"source": rel_source, "target": target_text, "kind": "wiki"})
            elif len(matches) > 1 and "/" not in key:
                ambiguous.append(
                    {
                        "source": rel_source,
                        "target": target_text,
                        "matches": [str(match.relative_to(target)) for match in matches],
                    }
                )
        for target_text in MARKDOWN_LINK.findall(text):
            clean = target_text.strip().split("#", 1)[0]
            if not clean or "://" in clean or clean.startswith(("mailto:", "codex:", "claude:")):
                continue
            destination = (path.parent / clean).resolve()
            if not destination.exists():
                broken.append(
                    {"source": rel_source, "target": target_text, "kind": "markdown"}
                )

        parts = set(path.relative_to(target).parts)
        if parts & {"Members", "Groups", "Commitments"} and "_templates" not in parts:
            metadata = frontmatter(text)
            for field in ("type", "status", "confidentiality"):
                if not metadata.get(field):
                    metadata_warnings.append({"file": rel_source, "missing": field})

    if broken:
        result["warnings"].append({"broken_links": broken})
    if ambiguous:
        result["warnings"].append({"ambiguous_wiki_links": ambiguous})
    if metadata_warnings:
        result["warnings"].append({"metadata": metadata_warnings})

    normalized: dict[tuple[str, str], list[str]] = {}
    for path in markdown:
        rel = path.relative_to(target)
        if not rel.parts or rel.parts[0] not in {"Members", "Groups"}:
            continue
        if path.name.lower() == "index.md":
            continue
        key = (rel.parts[0], re.sub(r"[^a-z0-9]+", "", path.stem.lower()))
        normalized.setdefault(key, []).append(str(rel))
    duplicates = [paths for paths in normalized.values() if len(paths) > 1]
    if duplicates:
        result["warnings"].append({"possible_entity_duplicates": duplicates})

    automation_issues = automation_findings(target / "System/Automation-Registry.md")
    if automation_issues:
        result["errors"].append({"enabled_automation_contracts": automation_issues})

    current_ready = (
        not missing_contract
        and not missing_indexes
        and manifest_schema == CURRENT_SCHEMA_VERSION
        and not storage_missing
        and not storage_invalid
    )
    baseline_ready = not missing_groups
    if baseline_ready and current_ready:
        result["contract_state"] = "ready"
    elif baseline_ready and manifest_schema != CURRENT_SCHEMA_VERSION:
        result["contract_state"] = "legacy_ready"
    else:
        result["contract_state"] = "partial"

    result["stats"]["warning_groups"] = len(result["warnings"])
    result["valid"] = not result["errors"]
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
    result = validate(Path(args.target))
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Target: {result['target']}")
        print(f"Valid contract: {result['valid']}")
        print(f"Contract state: {result['contract_state']}")
        print(f"Markdown files: {result['stats'].get('markdown_files', 0)}")
        for error in result["errors"]:
            print(f"ERROR: {error}")
        for warning in result["warnings"]:
            print(f"WARNING: {warning}")
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
