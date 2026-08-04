#!/usr/bin/env python3
"""Dry-run-first initializer for a filesystem root or connector staging area."""

from __future__ import annotations

import argparse
import json
import shutil
from datetime import date
from pathlib import Path


REQUIRED_DIRS = (
    "Groups",
    "Members",
    "Meetings/Group-Meetings",
    "Meetings/One-to-Ones",
    "Commitments",
    "Practice/Candidates",
    "Practice/Renewals",
    "Practice/Speakers",
    "Practice/Relationships",
    "ChairNet",
    "Inbox",
    "Life",
    "Sources/Writing-Samples",
    "Archive",
)


def safe_target(raw: str) -> Path:
    target = Path(raw).expanduser().resolve()
    home = Path.home().resolve()
    anchor = Path(target.anchor).resolve()
    if target in {home, anchor}:
        raise ValueError("Refusing to initialize a home directory or filesystem root.")
    if target.exists() and not target.is_dir():
        raise ValueError("Target exists but is not a directory.")
    return target


def build_plan(target: Path, asset_root: Path) -> dict:
    directories = [target / rel for rel in REQUIRED_DIRS]
    files = []
    skipped = []
    equivalents = {}

    legacy_preferences = target / "System/Preferences.md"
    use_legacy_preferences = (
        legacy_preferences.is_file()
        and not (target / "System/Operating-Profile.md").exists()
    )
    if use_legacy_preferences:
        equivalents["System/Operating-Profile.md"] = "System/Preferences.md"

    for source in sorted(asset_root.rglob("*")):
        if not source.is_file():
            continue
        relative = source.relative_to(asset_root)
        destination = target / relative
        directories.append(destination.parent)

        if str(relative).replace("\\", "/") in equivalents:
            skipped.append(str(relative))
            continue
        if destination.exists():
            skipped.append(str(relative))
            continue

        replacements = {}
        if relative.as_posix() == "System/Workspace-Manifest.md" and use_legacy_preferences:
            replacements["System/Operating-Profile.md"] = "System/Preferences.md"
        files.append((source, destination, relative, replacements))

    unique_dirs = sorted({path for path in directories}, key=lambda path: (len(path.parts), str(path)))
    return {
        "target": str(target),
        "directories": [str(path.relative_to(target)) for path in unique_dirs if not path.exists()],
        "files_to_create": [str(relative) for _, _, relative, _ in files],
        "files_skipped_existing": skipped,
        "declared_equivalents": equivalents,
        "_file_tuples": files,
        "_directory_paths": unique_dirs,
    }


def apply_plan(plan: dict) -> None:
    for directory in plan["_directory_paths"]:
        directory.mkdir(parents=True, exist_ok=True)
    today = date.today().isoformat()
    for source, destination, _, replacements in plan["_file_tuples"]:
        if destination.exists():
            continue
        if source.suffix.lower() == ".md":
            content = source.read_text(encoding="utf-8").replace("YYYY-MM-DD", today)
            for old, new in replacements.items():
                content = content.replace(old, new)
            destination.write_text(content, encoding="utf-8", newline="\n")
        else:
            shutil.copy2(source, destination)


def public_plan(plan: dict, applied: bool) -> dict:
    return {
        "target": plan["target"],
        "backend_scope": "filesystem",
        "mode": "applied" if applied else "dry-run",
        "directories_to_create": plan["directories"],
        "files_to_create": plan["files_to_create"],
        "files_skipped_existing": plan["files_skipped_existing"],
        "declared_equivalents": plan["declared_equivalents"],
        "storage_manifest_requires_configuration": True,
        "overwrite": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--target",
        required=True,
        help="Confirmed filesystem root or task-scoped connector staging directory",
    )
    parser.add_argument("--apply", action="store_true", help="Create missing items")
    parser.add_argument("--json", action="store_true", help="Emit JSON")
    args = parser.parse_args()

    try:
        target = safe_target(args.target)
    except ValueError as error:
        parser.error(str(error))

    asset_root = Path(__file__).resolve().parent.parent / "assets" / "workspace"
    if not asset_root.is_dir():
        parser.error(f"Workspace assets not found: {asset_root}")
    plan = build_plan(target, asset_root)
    if args.apply:
        apply_plan(plan)
    output = public_plan(plan, args.apply)
    if args.json:
        print(json.dumps(output, indent=2))
    else:
        print(f"Mode: {output['mode']}")
        print(f"Target: {output['target']}")
        print(f"Directories to create: {len(output['directories_to_create'])}")
        print(f"Files to create: {len(output['files_to_create'])}")
        print(f"Existing files preserved: {len(output['files_skipped_existing'])}")
        for path in output["files_to_create"]:
            print(f"CREATE: {path}")
        for path in output["files_skipped_existing"]:
            print(f"PRESERVE: {path}")
        for default, equivalent in output["declared_equivalents"].items():
            print(f"EQUIVALENT: {default} -> {equivalent}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
