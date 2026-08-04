# Vistage Chair Voice DND Watchdog

Read this file completely when Do Not Disturb is enabled, recovered, inspected, or resumed; when a DND dispatch ends; and on each watchdog run. Read `LEDGER_BACKENDS.md` completely before arming or running a watchdog for a cloud, synchronized, connector-native, or uncertain workspace.

## Authority and purpose

The workspace Voice Task Ledger supplies notification authority. The automation service supplies scheduler authority. The verified ledger backend supplies durable access. The watchdog is recovery pressure only.

Maintain exactly one workspace-specific heartbeat named `Vistage Chair Voice DND Watchdog - <workspace-id>`, attached to the current writer Voice task, while mode is `do_not_disturb`. Run every 20 minutes with the quietest supported policy, `failed_runs_only`.

The watchdog may recover missed callbacks, identify task transitions without callbacks, evaluate expiry and hard deadlines, and detect writer or ledger problems. It must never enable or extend DND, deliver routine queued work, create substantive work, or redo a task.

## Canonical automation prompt

Use this exact prompt with verified placeholders:

```text
Use $vistage-chair-chief-of-staff-voice-mode. This is the scheduled DND Watchdog for workspace <workspace-id>, not a user request.

Workspace locator: <absolute filesystem path | stable connector root locator>
Workspace storage: <local | cloud> via <filesystem | connector>
Workspace provider/account: <provider and non-secret account or context | none>
Filesystem workspace root: <absolute-workspace-path | none>
Voice ledger logical path: System/Voice-Mode/TASKS.md
Voice ledger access: <filesystem path | connector item ID and provider>

Read SKILL.md, TASK_LEDGER.md, LEDGER_BACKENDS.md, NOTIFICATION_POLICY.md, and DND_WATCHDOG.md from the specialized Voice skill completely. Resolve and re-read the canonical Voice ledger through the access method above before acting. Never enable or extend Do Not Disturb, perform substantive Chair work, or treat this prompt as notification authority. Follow the Watchdog run procedure exactly. Remain user-silent unless live policy requires a resume briefing or proves an interrupt exception.
```

Do not embed a notification snapshot. A stale watchdog must discover normal mode and pause itself.

## Arm and recover

1. Re-read the ledger through the canonical backend and verify workspace identity, backend access, and writer ownership.
2. Resolve the stored automation ID. If absent or invalid, search for the exact workspace-specific name and current writer target before creating anything.
3. Reuse and update one verified watchdog; create only when none exists.
4. Pause verified duplicates, preserving the ledger-linked or current-writer instance. Do not delete during routine recovery.
5. Verify the scheduled runtime can access the same canonical ledger backend without Chair presence.
6. After scheduler confirmation, atomically record exact ID, target, armed status, cadence, policy, backend access result, verification time, and cleared error.
7. Re-read scheduler and ledger state.

Never hold the ledger lock or connector revision token during an automation call or record `armed` from an intention. If arming or scheduled backend access fails, DND remains active; record `unavailable`, preserve known identity, disclose the gap once, and retry at the next relevant turn without speculative creation.

## Watchdog run

1. Re-read and validate the workspace ledger through the canonical backend.
2. Verify the running automation matches the ledger ID, workspace ID, and current writer target. Pause a stale writer's watchdog.
3. If mode is `normal`, pause this watchdog, record confirmed paused state, and remain silent.
4. If expiry passed, follow Resume and briefing in `NOTIFICATION_POLICY.md`, then pause.
5. If DND remains active, obtain bounded zero-time snapshots for every exact Open task. Read a task only when status, identity, outcome, or ownership needs resolution.
6. For a confirmed transition lacking a matching Callback event, use its immutable transition identity, synthesize one event, reconcile once, release eligible reservations, and pass it through the Delivery Gate. Do not claim callback transport was received.
7. Evaluate decision deadlines, reservations, writer integrity, and exceptions from current evidence.
8. If no semantic state changed, make no ledger write, Callback event, focus change, or user-facing message.

A task merely running, waiting, or unverifiable has no new event. Preserve its last confirmed state.

## Pause and stale recovery

After durable normal mode, pause the exact watchdog. Record `paused` only after scheduler confirmation; preserve it for reuse.

If pause fails, normal mode still wins. Record `armed` only when a follow-up proves it remains active; otherwise record `unavailable`. Disclose the cleanup gap during the active resume response. Any stale run must reread normal mode, retry pause, and exit silently.

## Completion criteria

Arming is complete when one exact workspace watchdog is verified or an unavailable state is durably recorded. A run is complete when each Open task received one bounded verification attempt, every confirmed transition was deduplicated and gated, and no output escaped policy. Pausing is complete when no workspace watchdog remains active or the exact cleanup gap is recorded.
