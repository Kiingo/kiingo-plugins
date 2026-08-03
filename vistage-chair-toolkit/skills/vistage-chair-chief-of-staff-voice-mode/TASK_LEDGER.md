# Vistage Chair Voice Task Ledger

Read this file completely on Voice activation or resume, after context compaction, restart, interruption, and whenever workspace identity, task memory, notification state, or claims are uncertain. It is the authority for ledger location, schema, writing, recovery, and gardening. Read `NOTIFICATION_POLICY.md` for delivery semantics.

## Contents

- Location and authority
- Workspace resolution
- Canonical schema
- Activation and recovery
- Confirmed transitions
- Atomic write protocol
- Ledger gardening
- Failure and recovery

## Location and authority

The only writable ledger is:

`<verified Chair workspace>/System/Voice-Mode/TASKS.md`

Never create a personal-vault, Obsidian, global, home-directory, skill-directory, or per-session ledger. A missing or stale synced workspace is not permission to create a competitor.

Authority is divided deliberately:

- task/provider tools: live task state;
- workspace Voice ledger: notification mode, writer, reservations, callbacks, focus, and recovery evidence;
- canonical second-brain records: substantive Chair knowledge, decisions, commitments, and artifacts;
- automation service: live watchdog schedule;
- `System/Automation-Registry.md`: discoverability view, pointing to this ledger for watchdog runtime state;
- Session Task Set and Session Notification State: in-context caches.

The ledger is assistant-managed and `chair-private`. Store only minimum coordination summaries and canonical artifact links. Never store full emails, transcripts, member notes, credentials, or duplicated second-brain content.

## Workspace resolution

Resolve the root through the scoped project or explicit path, then verify `START-HERE.md` and the workspace manifest or declared legacy equivalents under `vistage-chair-chief-of-staff`.

Use `scripts/voice_ledger.py inspect --workspace <root>`. Normal dispatch requires a `ready` or `legacy_ready` Chief of Staff workspace and one Voice ledger identity. An absent or partial workspace may receive only safe bootstrap infrastructure before substantive work is routed. A `needs_repair` workspace fails closed.

After first initialization, add a narrow manifest extension declaration containing the workspace ID and `System/Voice-Mode/TASKS.md`. Do not overwrite or restructure the manifest. If this link cannot be recorded safely, retain the verified ledger and disclose the discoverability gap.

On another computer, use the synced copy of the same Chair workspace and ledger identity. Stop writer transitions when sync freshness or ownership is ambiguous.

## Authority and ownership

Before each write, re-read and compare the current SHA-256 with the last verified hash. Preserve nonconflicting human edits. Stop when an edit damages schema or makes identity, task state, notification mode, or ownership ambiguous.

`writer_source` owns Notification state, DND watchdog, Sources, Open tasks, Closed tasks, and Callback events. A routed visible task may add, update, or release only Reservations bearing its exact task identity, using the same atomic protocol. A competing live writer must be resolved by the Chair before duplicate-sensitive work continues.

## Canonical schema

Initialize schema 1 with `scripts/voice_ledger.py init`. The generated ledger uses this structure:

```markdown
---
type: vistage-chair-voice-task-ledger
schema: 1
confidentiality: chair-private
workspace_id: "stable-workspace-id"
workspace_root_last_verified: "absolute local path"
ledger_relative_path: "System/Voice-Mode/TASKS.md"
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

Use deterministic keys such as `voice:<workspace-id>:chair-brief:<scope>` or a provider-specific immutable ID. Record held state, owner source, owner task, minimal nonoverlap scope, acquisition time, and related task IDs. Never key from names, subjects, or approximate prose when an immutable ID exists.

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

1. Resolve exactly one workspace and ledger path.
2. Inspect and validate the existing ledger; initialize once when safely absent.
3. Verify workspace ID against the ledger and manifest declaration when present.
4. Refresh Session Notification State. Process an expired notification time under `NOTIFICATION_POLICY.md`.
5. Merge ledger candidates with Session candidates and exhaustively paginated visible tasks; deduplicate and verify live state.
6. Claim writer ownership only after excluding another live writer.
7. Reconcile the workspace-specific watchdog with live mode.
8. Record the ledger hash and verified state in Session context.

Recovery is complete only when workspace identity, schema, mode, writer, task and Callback candidates, watchdog state, and Session caches agree or each gap is explicit.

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

## Atomic write protocol

Use `scripts/voice_ledger.py` for initialization, validation, hashing, and replacement.

For every transition:

1. Run `inspect` and retain the exact current hash.
2. Re-read and validate the current ledger.
3. Prepare one sibling candidate containing one logical transition.
4. Run `replace --workspace <root> --candidate <path> --expected-sha256 <hash>`.
5. The script acquires an exclusive sibling lock, rechecks the hash, validates workspace and candidate identity, atomically replaces the ledger, removes the lock, and reports the new hash.
6. Re-run `validate` or `inspect` and verify the exact transition once.

Never hold the lock across task, provider, automation, or user interaction. If locking or atomic replacement is unavailable, stop before writing.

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
- **Malformed ledger:** preserve it, make a recoverable diagnostic copy beside it, and stop normal writes.
- **Missing notification state:** do not dispatch; fail quiet for routine callbacks while recovering.
- **Watchdog unavailable:** keep durable mode, record the scheduler gap, and do not create speculative duplicates.
- **Stale or duplicate watchdog:** preserve the ledger-linked/current-writer instance and pause extras.
- **Locked ledger:** retry briefly; do not dispatch duplicate-sensitive work without a committed reservation.
- **Sync conflict or second machine:** stop writer transitions until one authoritative current copy and writer exist.
- **Remote action succeeded but ledger write failed:** retain confirmed Session evidence, retry from a fresh hash, disclose the durable gap, and do not repeat the remote action.
- **Callback write failed:** retain the exact event in Session state, apply the Delivery Gate, and use the minimum exception only when silence risks losing the result or notification authority.

Never claim that a Markdown ledger transactionally proves remote action, assistant delivery, or user-interface receipt.
