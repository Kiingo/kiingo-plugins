# Vistage Chair Voice Task Ledger

Read this file completely on Voice activation or resume, after context compaction, restart, interruption, and whenever workspace identity, task memory, notification state, ledger access, or claims are uncertain. This file is the authority for ledger schema, state transitions, recovery, and gardening. Read `LEDGER_BACKENDS.md` for storage access and `NOTIFICATION_POLICY.md` for delivery semantics.

## Contents

- Location and authority
- Workspace and backend resolution
- Authority and ownership
- Canonical schema
- Activation and recovery
- Confirmed transitions
- Write protocol
- Ledger gardening
- Failure and recovery

## Location and authority

The only writable ledger is the logical file:

`System/Voice-Mode/TASKS.md`

inside the verified canonical Chair workspace.

Never create a personal-vault, Obsidian, global, home-directory, skill-directory, per-session, downloaded, backup, or staging ledger. A stale synced workspace or inaccessible connector is not permission to create a competitor.

Authority is divided deliberately:

- task/provider tools: live task state;
- workspace Voice ledger: notification mode, writer, reservations, callbacks, focus, and recovery evidence;
- canonical second-brain records: substantive Chair knowledge, decisions, commitments, and artifacts;
- automation service: live watchdog schedule;
- `System/Automation-Registry.md`: discoverability view, pointing to this ledger for watchdog runtime state;
- `System/Workspace-Manifest.md`: canonical storage locator and access state;
- Session Task Set and Session Notification State: in-context caches.

The ledger is assistant-managed and `chair-private`. Store only minimum coordination summaries and canonical artifact links. Never store full emails, transcripts, member notes, credentials, duplicated second-brain content, connector tokens, cookies, or provider secrets.

## Workspace and backend resolution

Resolve the workspace through the scoped project or explicit locator, then verify `START-HERE.md` and the workspace manifest or declared legacy equivalents under `vistage-chair-chief-of-staff`.

Normal dispatch requires:

- one structural state: `ready` or `legacy_ready`;
- storage access state: `reachable`;
- one Voice ledger identity at `System/Voice-Mode/TASKS.md`;
- one qualified ledger access mode under `LEDGER_BACKENDS.md`.

For filesystem access, including a synchronized cloud folder, use `scripts/voice_ledger.py inspect --workspace <root>`. The script accepts only a resolved local filesystem root.

For connector-native access, do not use the filesystem script against a downloaded copy. Use a connector ledger adapter only if it supports conditional update and passes `LEDGER_BACKENDS.md`; otherwise fail closed for dispatch, DND, and callback durability.

After first initialization, add a narrow manifest extension declaration containing the workspace ID, logical ledger path, and access mode. Do not overwrite or restructure the manifest. If this link cannot be recorded safely, retain the verified ledger and disclose the discoverability gap.

On another computer, use the same canonical workspace and ledger identity through its verified backend. Stop writer transitions when sync freshness, connector revision, root identity, or ownership is ambiguous.

## Authority and ownership

Before each write, re-read the ledger and compare the current filesystem SHA-256 or connector revision evidence with the last verified state. Preserve nonconflicting human edits. Stop when an edit damages schema or makes identity, task state, notification mode, backend, or ownership ambiguous.

`writer_source` owns Notification state, DND watchdog, Sources, Open tasks, Closed tasks, and Callback events. A routed visible task may add, update, or release only Reservations bearing its exact task identity, using the same backend-qualified protocol. A competing live writer must be resolved by the Chair before duplicate-sensitive work continues.

## Canonical schema

Initialize new ledgers with schema 2. Existing schema-1 ledgers remain valid for legacy filesystem workspaces; do not migrate them during ordinary operation unless the Chair authorizes a recovery or migration step.

Schema 2 uses this structure:

```markdown
---
type: vistage-chair-voice-task-ledger
schema: 2
confidentiality: chair-private
workspace_id: "stable-workspace-id"
storage_residency: "local | cloud"
access_mode: "filesystem | connector"
storage_provider: "none or discovered provider key"
account_context: "non-secret account or tenant label"
workspace_locator: "absolute local path or stable provider root locator"
workspace_root_last_verified: "absolute local path or none"
workspace_locator_display: "human-visible location"
ledger_relative_path: "System/Voice-Mode/TASKS.md"
ledger_item_id: "none or stable provider item id"
writer_source: "voice-thread-id"
writer_host: "host-id-or-unknown"
updated_at: "ISO-8601 timestamp with offset"
---

# Vistage Chair Voice Task Ledger

## Notification state

- mode: normal
- notification_until: none
- changed_at: ISO-8601 timestamp
- changed_by_source: voice-thread-id
- changed_via: initialization
- last_briefing_batch: none
- last_briefed_at: none

## DND watchdog

- automation_id: none
- automation_name: Vistage Chair Voice DND Watchdog - stable-workspace-id
- status: paused
- target_thread: voice-thread-id
- target_host: host-id-or-unknown
- cadence_minutes: 20
- notification_policy: failed_runs_only
- verified_at: none
- verified_via: initialization
- last_error: none

## Sources

### voice-thread-id
- host_id: host-id-or-unknown
- status: active
- focus_task: none
- last_confirmed_at: ISO-8601 timestamp
- next: none

## Reservations

## Open tasks

## Closed tasks

## Callback events
```

### Source records

Each source heading uses its exact Voice thread ID and records host, active/inactive status, focused task, last confirmation, and one next action.

### Reservation records

Use deterministic keys such as `voice:<workspace-id>:chair-brief:<scope>` or a provider-specific immutable ID. Record held state, owner source, owner task, minimum nonoverlap scope, acquisition time, and related task IDs. Never key from names, subjects, or approximate prose when an immutable ID exists.

### Task records

Each Open or Closed task heading uses the exact thread or unresolved client-thread ID and records:

- title;
- status: `active`, `waiting`, `blocked`, `completed`, or `archived`;
- source threads, thread ID, host ID, and client-thread ID;
- focused sources and current claim;
- last confirmed outcome and time;
- verification time and authority;
- next action and owner: `task`, `Chair`, `human_staff`, `external`, or `unknown`;
- callback state and source;
- notification snapshots and dispatch time;
- last callback, delivery state, and reported time;
- canonical artifact path or provider object;
- reservation keys;
- significant confirmed history.

Uncertainty is not a task status. Preserve the last confirmed status, use unknown ownership where necessary, and record the verification need.

### Callback events

Each event heading uses an exact callback event ID. Record source, task identity, ID origin, immutable transition key, aliases, event and confirmed status, occurrence and receipt times, minimum summary, canonical artifact, next action and owner, decision and deadline, suggested attention, delivery state and reason, briefing batch, and report time.

The queue is the set of Callback events whose delivery state is `queued`; never store a separate count.

## Activation and recovery

1. Resolve exactly one workspace locator and ledger identity.
2. Inspect and validate the existing ledger; initialize once when safely absent.
3. Verify workspace ID against the ledger and manifest declaration when present.
4. Verify backend access, sync state or connector revision evidence, and scheduled-runtime eligibility.
5. Refresh Session Notification State. Process an expired notification time under `NOTIFICATION_POLICY.md`.
6. Merge ledger candidates with Session candidates and exhaustively paginated visible tasks; deduplicate and verify live state.
7. Claim writer ownership only after excluding another live writer.
8. Reconcile the workspace-specific watchdog with live mode.
9. Record the ledger hash or connector revision evidence and verified state in Session context.

Recovery is complete only when workspace identity, schema, mode, backend, writer, task and Callback candidates, watchdog state, and Session caches agree or each gap is explicit.

## Confirmed transitions

- Change notification mode only after an exact command commits or stored expiry is observed.
- Change watchdog state only after scheduler confirmation.
- Reserve duplicate-sensitive scope before dispatch.
- Change task, focus, provider, callback, or closure facts only after a confirming result.
- A queued creation returning only a client-thread ID remains `waiting` until exact identity resolves.
- A dispatch snapshot records provenance, never current delivery authority.
- Deduplicate inbound callbacks by exact event ID and transition key before reconciliation or delivery.
- A watchdog-discovered transition may create an event but does not prove callback transport.
- A proven alias never creates another event or relay.
- `last_reported_to_chair_at` changes only for relayed or interrupt-exception events.
- Repeated checks with no semantic change update no history; a watchdog no-op writes nothing.
- Release reservations after confirmed completion, handoff, cancellation, or failed dispatch.
- Move tasks to Closed only after live terminal confirmation.
- Never silently delete a task, reservation history, or Callback event.

## Write protocol

Use the protocol in `LEDGER_BACKENDS.md` for the selected backend.

For filesystem transitions:

1. Run `scripts/voice_ledger.py inspect --workspace <root>` and retain the exact current hash.
2. Re-read and validate the current ledger.
3. Prepare one sibling candidate containing one logical transition.
4. Run `scripts/voice_ledger.py replace --workspace <root> --candidate <path> --expected-sha256 <hash>`.
5. The script acquires an exclusive sibling lock, rechecks the hash, validates workspace and candidate identity, atomically replaces the ledger, removes the lock, and reports the new hash.
6. Re-run `validate` or `inspect` and verify the exact transition once.
7. For cloud residency reached through filesystem access, verify that the replacement produced no conflict file or unresolved upload state.

Never hold the lock, a connector revision token, or a candidate file across task, provider, automation, or user interaction. If locking, conditional update, atomic replacement, or sync verification is unavailable, stop before writing.

## Ledger gardening

The Voice ledger is operational state inside the second brain, not a knowledge warehouse.

- Keep Open tasks, held reservations, queued events, current writer and notification state active.
- Keep recently closed tasks and delivered events for the retention period declared in `System/Boundaries.md` or the operating profile.
- Archive older reconciled records under `System/Voice-Mode/Archive/YYYY-MM.md` only after canonical artifacts and delivery are verified.
- Preserve exact IDs and transition keys in the archive for deduplication.
- Never archive queued events, held reservations, unresolved decisions, active tasks, or the current notification/watchdog record.
- Preview bulk compaction, use a checkpoint, validate links and ledger before and after, and record accepted cleanup conditions in Brain Health.

## Failure and recovery

- **Missing or ambiguous workspace:** stop ledger creation and ask for the intended Chair workspace.
- **Missing manifest in legacy-ready workspace:** use verified `START-HERE.md` and declared equivalents; record the manifest gap rather than creating a competing root.
- **Backend unqualified:** continue bounded read-only live help when useful, but do not dispatch duplicate-sensitive work, arm DND, or claim callback durability.
- **Malformed ledger:** preserve it, make a recoverable diagnostic copy beside it, and stop normal writes.
- **Missing notification state:** do not dispatch; fail quiet for routine callbacks while recovering.
- **Watchdog unavailable:** keep durable mode, record the scheduler gap, and do not create speculative duplicates.
- **Stale or duplicate watchdog:** preserve the ledger-linked/current-writer instance and pause extras.
- **Locked ledger:** retry briefly; do not dispatch duplicate-sensitive work without a committed reservation.
- **Sync conflict or second machine:** stop writer transitions until one authoritative current copy and writer exist.
- **Connector authentication or revision failure:** stop writes, preserve Session evidence, and request reconnection or reconciliation.
- **Restored backup or duplicate ledger:** treat as split-brain until every open task, queued event, held reservation, writer, and watchdog identity is reconciled.
- **Remote action succeeded but ledger write failed:** retain confirmed Session evidence, retry from a fresh hash or revision, disclose the durable gap, and do not repeat the remote action.
- **Callback write failed:** retain the exact event in Session state, apply the Delivery Gate, and use the minimum exception only when silence risks losing the result or notification authority.

Never claim that a Markdown ledger transactionally proves remote action, assistant delivery, or user-interface receipt.
