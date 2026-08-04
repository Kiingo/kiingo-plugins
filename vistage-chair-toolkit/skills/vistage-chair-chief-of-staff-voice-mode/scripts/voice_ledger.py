#!/usr/bin/env python3
"""Filesystem adapter for a Chair Voice ledger.

This script initializes, inspects, validates, hashes, and atomically replaces
the canonical Voice ledger only when the selected workspace is reachable through
a local filesystem path, including a locally synchronized cloud folder.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import uuid
from datetime import datetime
from pathlib import Path


LEDGER_RELATIVE = Path("System/Voice-Mode/TASKS.md")
REQUIRED_HEADINGS = (
    "# Vistage Chair Voice Task Ledger",
    "## Notification state",
    "## DND watchdog",
    "## Sources",
    "## Reservations",
    "## Open tasks",
    "## Closed tasks",
    "## Callback events",
)
REQUIRED_FRONTMATTER = {
    "type": "vistage-chair-voice-task-ledger",
    "confidentiality": "chair-private",
    "ledger_relative_path": "System/Voice-Mode/TASKS.md",
}
SUPPORTED_SCHEMAS = {"1", "2"}
SCHEMA2_REQUIRED = (
    "storage_residency",
    "access_mode",
    "storage_provider",
    "account_context",
    "workspace_locator",
    "workspace_root_last_verified",
    "workspace_locator_display",
    "ledger_item_id",
)
VALID_RESIDENCY = {"local", "cloud"}
VALID_ACCESS_MODE = {"filesystem", "connector"}
VALID_MODES = {"normal", "do_not_disturb"}
VALID_WATCHDOG = {"armed", "paused", "unavailable", "unknown"}


def now() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def quote(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def safe_workspace(raw: str) -> Path:
    workspace = Path(raw).expanduser().resolve()
    home = Path.home().resolve()
    anchor = Path(workspace.anchor).resolve()
    if workspace in {home, anchor}:
        raise ValueError("Refusing a home directory or filesystem root as a Chair workspace.")
    if not workspace.is_dir():
        raise ValueError("Chair workspace is not an existing directory.")
    if not (workspace / "START-HERE.md").is_file():
        raise ValueError("START-HERE.md is missing; the Chair workspace is not verified.")
    has_manifest = (workspace / "System/Workspace-Manifest.md").is_file()
    has_legacy_profile = any(
        (workspace / relative).is_file()
        for relative in ("System/Operating-Profile.md", "System/Preferences.md")
    )
    if not has_manifest and not has_legacy_profile:
        raise ValueError("No workspace manifest or operating-profile equivalent was found.")
    return workspace


def ledger_path(workspace: Path) -> Path:
    path = (workspace / LEDGER_RELATIVE).resolve()
    if workspace not in path.parents:
        raise ValueError("Resolved ledger path escapes the Chair workspace.")
    return path


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def file_hash(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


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
        raw = value.strip()
        if raw.startswith('"') and raw.endswith('"'):
            try:
                parsed = json.loads(raw)
            except json.JSONDecodeError:
                parsed = raw.strip('"')
        else:
            parsed = raw.strip("'")
        values[key.strip()] = str(parsed)
    return values


def bullet_value(text: str, heading: str, field: str) -> str | None:
    start = text.find(f"## {heading}")
    if start < 0:
        return None
    next_heading = text.find("\n## ", start + 4)
    section = text[start : next_heading if next_heading >= 0 else len(text)]
    match = re.search(rf"^- {re.escape(field)}:\s*(.+?)\s*$", section, re.MULTILINE)
    return match.group(1).strip() if match else None


def validate_text(text: str, expected_workspace_id: str | None = None) -> list[str]:
    errors: list[str] = []
    meta = frontmatter(text)
    for field, expected in REQUIRED_FRONTMATTER.items():
        if meta.get(field) != expected:
            errors.append(f"Frontmatter {field!r} must equal {expected!r}.")
    schema = meta.get("schema")
    if schema not in SUPPORTED_SCHEMAS:
        errors.append(f"Frontmatter 'schema' must be one of {sorted(SUPPORTED_SCHEMAS)}.")
    for field in ("workspace_id", "workspace_root_last_verified", "writer_source", "writer_host", "updated_at"):
        if not meta.get(field) or meta[field].lower() == "none":
            errors.append(f"Frontmatter {field!r} must be populated.")
    if schema == "2":
        for field in SCHEMA2_REQUIRED:
            if not meta.get(field):
                errors.append(f"Frontmatter {field!r} must be populated for schema 2.")
        if meta.get("storage_residency") not in VALID_RESIDENCY:
            errors.append(f"storage_residency must be one of {sorted(VALID_RESIDENCY)}.")
        if meta.get("access_mode") not in VALID_ACCESS_MODE:
            errors.append(f"access_mode must be one of {sorted(VALID_ACCESS_MODE)}.")
        if meta.get("access_mode") == "connector":
            errors.append("Connector-native Voice ledgers require a connector ledger adapter, not this filesystem adapter.")
    if expected_workspace_id and meta.get("workspace_id") != expected_workspace_id:
        errors.append("Candidate workspace_id differs from the current ledger.")
    for heading in REQUIRED_HEADINGS:
        if heading not in text:
            errors.append(f"Missing required heading: {heading}")
    mode = bullet_value(text, "Notification state", "mode")
    if mode not in VALID_MODES:
        errors.append(f"Notification mode must be one of {sorted(VALID_MODES)}.")
    watchdog = bullet_value(text, "DND watchdog", "status")
    if watchdog not in VALID_WATCHDOG:
        errors.append(f"Watchdog status must be one of {sorted(VALID_WATCHDOG)}.")
    if text.count("## Notification state") != 1 or text.count("## DND watchdog") != 1:
        errors.append("Notification state and DND watchdog headings must each appear once.")
    callback_part = text.split("## Callback events", 1)[1] if "## Callback events" in text else ""
    callback_ids = re.findall(r"^###\s+(.+?)\s*$", callback_part, re.MULTILINE)
    duplicates = sorted({event_id for event_id in callback_ids if callback_ids.count(event_id) > 1})
    if duplicates:
        errors.append(f"Duplicate Callback event IDs: {duplicates}")
    return errors


def manifest_workspace_id(workspace: Path) -> str | None:
    manifest = workspace / "System/Workspace-Manifest.md"
    if not manifest.is_file():
        return None
    text = manifest.read_text(encoding="utf-8")
    meta = frontmatter(text)
    if meta.get("workspace_id"):
        return meta["workspace_id"]
    match = re.search(r"^- Workspace ID:[ \t]*(.*?)[ \t]*$", text, re.MULTILINE)
    value = match.group(1).strip() if match else ""
    return value or None


def render_ledger(
    workspace: Path,
    workspace_id: str,
    writer_source: str,
    writer_host: str,
    storage_residency: str,
    storage_provider: str,
    account_context: str,
    workspace_locator_display: str,
) -> str:
    timestamp = now()
    automation_name = f"Vistage Chair Voice DND Watchdog - {workspace_id}"
    workspace_text = str(workspace)
    return f"""---
type: vistage-chair-voice-task-ledger
schema: 2
confidentiality: chair-private
workspace_id: {quote(workspace_id)}
storage_residency: {quote(storage_residency)}
access_mode: "filesystem"
storage_provider: {quote(storage_provider)}
account_context: {quote(account_context)}
workspace_locator: {quote(workspace_text)}
workspace_root_last_verified: {quote(workspace_text)}
workspace_locator_display: {quote(workspace_locator_display)}
ledger_relative_path: {quote(LEDGER_RELATIVE.as_posix())}
ledger_item_id: "none"
writer_source: {quote(writer_source)}
writer_host: {quote(writer_host)}
updated_at: {quote(timestamp)}
---

# Vistage Chair Voice Task Ledger

> Assistant-managed operational state. Avoid editing while Voice Mode is active.

## Notification state

- mode: normal
- notification_until: none
- changed_at: {timestamp}
- changed_by_source: {writer_source}
- changed_via: initialization
- last_briefing_batch: none
- last_briefed_at: none

## DND watchdog

- automation_id: none
- automation_name: {automation_name}
- status: paused
- target_thread: {writer_source}
- target_host: {writer_host}
- cadence_minutes: 20
- notification_policy: failed_runs_only
- verified_at: none
- verified_via: initialization
- last_error: none

## Sources

### {writer_source}
- host_id: {writer_host}
- status: active
- focus_task: none
- last_confirmed_at: {timestamp}
- next: none

## Reservations

## Open tasks

## Closed tasks

## Callback events
"""


def acquire_lock(path: Path):
    lock = path.with_suffix(path.suffix + ".lock")
    handle = open(lock, "x", encoding="utf-8")
    handle.write(f"pid={os.getpid()} acquired_at={now()}\n")
    handle.flush()
    return lock, handle


def release_lock(lock: Path, handle) -> None:
    try:
        handle.close()
    finally:
        try:
            lock.unlink()
        except FileNotFoundError:
            pass


def output(payload: dict, exit_code: int = 0) -> int:
    print(json.dumps(payload, indent=2))
    return exit_code


def command_inspect(args) -> int:
    workspace = safe_workspace(args.workspace)
    path = ledger_path(workspace)
    if not path.is_file():
        return output(
            {
                "workspace": str(workspace),
                "ledger": str(path),
                "exists": False,
                "manifest_workspace_id": manifest_workspace_id(workspace),
            }
        )
    text = path.read_text(encoding="utf-8")
    meta = frontmatter(text)
    errors = validate_text(text)
    queued = len(re.findall(r"^- delivery_state:\s*queued\s*$", text, re.MULTILINE))
    return output(
        {
            "workspace": str(workspace),
            "ledger": str(path),
            "exists": True,
            "valid": not errors,
            "errors": errors,
            "sha256": file_hash(path),
            "schema": meta.get("schema"),
            "workspace_id": meta.get("workspace_id"),
            "storage_residency": meta.get("storage_residency"),
            "access_mode": meta.get("access_mode"),
            "storage_provider": meta.get("storage_provider"),
            "account_context": meta.get("account_context"),
            "workspace_locator": meta.get("workspace_locator"),
            "workspace_root_last_verified": meta.get("workspace_root_last_verified"),
            "workspace_root_matches": meta.get("workspace_root_last_verified") == str(workspace),
            "ledger_item_id": meta.get("ledger_item_id"),
            "writer_source": meta.get("writer_source"),
            "writer_host": meta.get("writer_host"),
            "notification_mode": bullet_value(text, "Notification state", "mode"),
            "notification_until": bullet_value(text, "Notification state", "notification_until"),
            "watchdog_status": bullet_value(text, "DND watchdog", "status"),
            "queued_callback_events": queued,
        },
        0 if not errors else 1,
    )


def command_init(args) -> int:
    workspace = safe_workspace(args.workspace)
    path = ledger_path(workspace)
    if path.exists():
        return output({"created": False, "ledger": str(path), "reason": "already_exists"}, 1)
    workspace_id = args.workspace_id or manifest_workspace_id(workspace) or str(uuid.uuid4())
    display = args.workspace_locator_display or str(workspace)
    content = render_ledger(
        workspace,
        workspace_id,
        args.writer_source,
        args.writer_host,
        args.storage_residency,
        args.storage_provider,
        args.account_context,
        display,
    )
    errors = validate_text(content)
    if errors:
        return output({"created": False, "errors": errors}, 1)
    path.parent.mkdir(parents=True, exist_ok=True)
    lock, handle = acquire_lock(path)
    candidate = path.with_suffix(path.suffix + ".candidate")
    try:
        if path.exists():
            return output({"created": False, "ledger": str(path), "reason": "created_by_other_writer"}, 1)
        candidate.write_text(content, encoding="utf-8", newline="\n")
        os.replace(candidate, path)
    finally:
        if candidate.exists():
            candidate.unlink()
        release_lock(lock, handle)
    return output(
        {
            "created": True,
            "ledger": str(path),
            "workspace_id": workspace_id,
            "schema": "2",
            "storage_residency": args.storage_residency,
            "access_mode": "filesystem",
            "storage_provider": args.storage_provider,
            "manifest_update_required": manifest_workspace_id(workspace) != workspace_id,
            "sha256": file_hash(path),
        }
    )


def command_validate(args) -> int:
    workspace = safe_workspace(args.workspace)
    path = ledger_path(workspace)
    if not path.is_file():
        return output({"valid": False, "ledger": str(path), "errors": ["Ledger does not exist."]}, 1)
    text = path.read_text(encoding="utf-8")
    errors = validate_text(text)
    return output(
        {"valid": not errors, "ledger": str(path), "sha256": file_hash(path), "errors": errors},
        0 if not errors else 1,
    )


def command_replace(args) -> int:
    workspace = safe_workspace(args.workspace)
    path = ledger_path(workspace)
    if not path.is_file():
        return output({"replaced": False, "errors": ["Ledger does not exist."]}, 1)
    candidate = Path(args.candidate).expanduser().resolve()
    if candidate.parent != path.parent or candidate == path or not candidate.is_file():
        return output(
            {"replaced": False, "errors": ["Candidate must be a distinct sibling file beside the ledger."]},
            1,
        )
    current_text = path.read_text(encoding="utf-8")
    current_meta = frontmatter(current_text)
    if current_meta.get("schema") == "2" and current_meta.get("access_mode") == "connector":
        return output({"replaced": False, "errors": ["Use a connector ledger adapter for connector-backed ledgers."]}, 1)
    candidate_text = candidate.read_text(encoding="utf-8")
    errors = validate_text(candidate_text, current_meta.get("workspace_id"))
    candidate_meta = frontmatter(candidate_text)
    if candidate_meta.get("ledger_relative_path") != LEDGER_RELATIVE.as_posix():
        errors.append("Candidate ledger_relative_path is invalid.")
    if candidate_meta.get("workspace_root_last_verified") != str(workspace):
        errors.append("Candidate workspace_root_last_verified differs from the resolved workspace.")
    if candidate_meta.get("schema") == "2" and candidate_meta.get("workspace_locator") != str(workspace):
        errors.append("Candidate workspace_locator differs from the resolved workspace.")
    if errors:
        return output({"replaced": False, "errors": errors}, 1)

    lock, handle = acquire_lock(path)
    try:
        actual = file_hash(path)
        if actual.upper() != args.expected_sha256.upper():
            return output(
                {
                    "replaced": False,
                    "errors": ["Ledger changed since it was read."],
                    "expected_sha256": args.expected_sha256.upper(),
                    "actual_sha256": actual,
                },
                1,
            )
        os.replace(candidate, path)
    finally:
        release_lock(lock, handle)
    return output({"replaced": True, "ledger": str(path), "sha256": file_hash(path)})


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    for name in ("inspect", "validate"):
        command = subparsers.add_parser(name)
        command.add_argument("--workspace", required=True)

    init = subparsers.add_parser("init")
    init.add_argument("--workspace", required=True)
    init.add_argument("--writer-source", required=True)
    init.add_argument("--writer-host", default="unknown")
    init.add_argument("--workspace-id")
    init.add_argument("--storage-residency", choices=sorted(VALID_RESIDENCY), default="local")
    init.add_argument("--storage-provider", default="none")
    init.add_argument("--account-context", default="local")
    init.add_argument("--workspace-locator-display")

    replace = subparsers.add_parser("replace")
    replace.add_argument("--workspace", required=True)
    replace.add_argument("--candidate", required=True)
    replace.add_argument("--expected-sha256", required=True)
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        if args.command == "inspect":
            return command_inspect(args)
        if args.command == "init":
            return command_init(args)
        if args.command == "validate":
            return command_validate(args)
        if args.command == "replace":
            return command_replace(args)
    except (OSError, ValueError) as error:
        return output({"error": str(error)}, 1)
    parser.error("Unknown command")
    return 2


if __name__ == "__main__":
    sys.exit(main())
