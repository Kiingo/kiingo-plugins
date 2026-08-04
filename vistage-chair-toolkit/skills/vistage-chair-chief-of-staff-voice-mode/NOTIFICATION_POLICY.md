# Vistage Chair Voice Notification Policy

Read this file completely before every Voice dispatch, callback delivery decision, notification command, activation, or recovery. It is the authority for callback contracts, Do Not Disturb behavior, interrupt exceptions, and queued briefing delivery. Read `LEDGER_BACKENDS.md` when storage access is non-local or uncertain. Read `DND_WATCHDOG.md` when its branch activates.

## Authority

The workspace Voice Task Ledger's `Notification state` is authoritative for Voice delivery mode. Session state is a cache. The automation service is authoritative for whether the watchdog is scheduled.

DND is scoped to one verified Chair workspace. It survives Voice restarts that resolve the same workspace, but it does not control other Chair workspaces, Codex interface changes, operating-system notifications, or notifications outside this skill.

## Source Voice Callback Contract

Copy this block exactly into every task creation, delegation, or follow-up prompt. Replace every angle-bracket placeholder with verified values.

```text
SOURCE VISTAGE CHAIR VOICE CALLBACK CONTRACT
Source Voice task: <source-thread-id>
Source Voice host: <exact source-host-id | unknown>
Verified Chair workspace locator: <absolute filesystem path | stable connector root locator>
Workspace storage: <local | cloud> via <filesystem | connector>
Workspace provider/account: <provider and non-secret account or context | none>
Filesystem workspace root: <absolute-workspace-path | none>
Workspace ID: <workspace-id>
Voice ledger logical path: System/Voice-Mode/TASKS.md
Voice ledger access: <filesystem path | connector item ID and provider>
Dispatch notification snapshot: <normal | do_not_disturb>
Snapshot recorded at: <ISO-8601 timestamp with offset>

Use $vistage-chair-chief-of-staff for the substantive work. Read the verified workspace instructions, START-HERE.md, manifest, boundaries, sources, storage locator, and applicable Chief of Staff references. Read live Voice notification state through the Voice ledger access method above; do not use a stale download, backup, or competing synced copy. Work only within the skill's immutable kernel and the workspace's authorized scope. Write durable results to canonical second-brain records, close decisions and commitments, garden touched material, and never edit either installed skill.

When you finish, are blocked, or need a decision, use `send_message_to_thread` to send the Source Voice task one concise report. If direct thread messaging is unavailable, put the same report in your final response.

Begin the report with this exact reminder:
Delivery Gate - Source Vistage Chair Voice: re-read the live Notification state in the workspace Voice Task Ledger. The dispatch snapshot was <normal | do_not_disturb>. Current ledger state, not this snapshot, is authoritative. If the live mode is do_not_disturb and no documented interrupt exception applies, reconcile the task, queue this report, and do not alert the Chair.

Then include:
- callback_id: <stable unique event ID>
- transition_key: <exact task/provider transition ID | none>
- task_identity: <exact thread ID, or client-thread ID until resolved>
- confirmed_status: <active | waiting | blocked | completed | archived>
- occurred_at: <ISO-8601 timestamp with offset | unknown>
- concise_outcome: <minimum useful confirmed result>
- canonical_artifact: <workspace-relative path or immutable provider ID | none>
- next_action: <one verified next action | none>
- next_owner: <task | Chair | human_staff | external | unknown>
- decision_needed: <specific decision | none>
- decision_deadline: <ISO-8601 timestamp with offset | none>
- suggested_attention: <routine | decision | urgent>
- recommended_next_step: <one recommendation | none>
```

The worker's suggested attention is evidence, not permission to interrupt.

Deduplicate first by exact callback ID, then by exact transition key. A proven alias refreshes verification but never creates a second event or delivery. Never merge events because their prose, status, or timestamps merely resemble one another.

## Delivery Gate

For every inbound report:

1. Re-read and validate the ledger; refresh Session Notification State.
2. Process an expired `notification_until` before choosing delivery.
3. Deduplicate callback ID and transition key.
4. Reconcile only confirmed task or provider facts.
5. Record exactly one outcome:
   - `relayed`: normal mode or explicit pull by the Chair;
   - `queued`: DND active with no exception;
   - `interrupt_exception`: DND active with a proven exception.
6. Match behavior to the outcome: concise relay, silence, or the minimum exception alert.

If live notification state cannot be verified, fail quiet for routine callbacks while recovering. If a confirmed result cannot be captured durably, ledger integrity may qualify as an exception.

## Do Not Disturb

While DND is active:

- Keep exactly one workspace-specific watchdog armed.
- Continue work the Chair requests.
- Continue callbacks, live verification, ledger reconciliation, reservation release, canonical writeback, and task closure.
- Queue suppressed Callback events; derive the queue count from events.
- Do not proactively relay routine results, change focus, or create a summary task.
- Do not treat `blocked`, `decision`, `urgent`, member importance, or renewal risk alone as permission to interrupt.

A routing acknowledgement directly answering the Chair is allowed. An explicit question is pull delivery: answer only its scope and mark included queued events relayed while keeping DND active.

## Interrupt exceptions

Interrupt only when current evidence proves one condition:

- immediate security, privacy, fraud, or physical-safety response;
- unauthorized consequential action or irreversible data-loss risk;
- the Chair's authorization expires before DND ends or before the next possible interaction when no expiry exists;
- a hard external deadline will be missed and no reversible mitigation exists;
- ledger integrity would lose a confirmed result or make notification authority unknowable;
- conflicting writer or duplicate-sensitive reservation requires the Chair before safe continuation; or
- the Chair explicitly required immediate notification for this exact event.

Record the exception, evidence, deadline, and why waiting is unsafe. Use the smallest alert required.

## Resume and briefing

On explicit or expiry-driven resume:

1. Re-read and validate the ledger.
2. Select every queued Callback event, deduplicated by exact event ID.
3. Build one briefing: Chair decisions first, completed outcomes second, other changes last.
4. In one atomic transition, set mode to `normal`, clear expiry, and mark the included events `relayed` with one batch ID and timestamp.
5. Pause the exact ledger-linked watchdog and record the confirmed scheduler result.
6. Re-read and verify the transition, then deliver the briefing once. If empty, say so plainly.

If the atomic transition fails, do not claim notifications resumed. A requested verified status may still be delivered as pull, with the durable gap named.

## Completion criteria

- Dispatch: exact callback contract, workspace locator, ledger access method, task identity, and notification snapshot are durably recorded.
- Callback: task state is reconciled and one delivery outcome is recorded.
- DND activation: durable mode and watchdog outcome are verified and acknowledged.
- Resume: normal mode, included event IDs, watchdog outcome, and one briefing are verified.
- Recovery: workspace, live mode, queued identities, Session state, and watchdog cache agree or each blocker is explicit.
