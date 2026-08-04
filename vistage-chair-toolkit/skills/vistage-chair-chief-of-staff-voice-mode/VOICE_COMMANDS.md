# Vistage Chair Voice Commands

Read this file completely only after the exact wake phrase in `SKILL.md` activates. The canonical prefix remains `voice command`.

## Recognition

After trimming outer whitespace:

1. Require the utterance to begin with `voice command`, case-insensitively.
2. Allow a comma or colon after the prefix.
3. Match the longest canonical command name exactly.
4. Allow only the utterance end, one terminal punctuation mark, or a modifier beginning with `with` in speech or `--` when typed.
5. Never use synonyms, fuzzy matching, inferred intent, abbreviations, or a wake phrase later in ordinary speech.
6. For an unknown name or invalid modifier, list canonical names, ask at most one clarification, and change nothing.
7. A command never supplies consequential authorization.

Canonical commands:

- `do not disturb`
- `resume notifications`
- `decisions`
- `sync`
- `chair brief`
- `prepare next`

## `do not disturb`

Accept no modifier, `with for <duration>`, `with until <date-and-time>`, or `with status`; typed forms use `--`. Resolve time in the Chair workspace timezone. Ambiguous or expired expressions require one clarification and no change.

For status, report verified mode, expiry, queued-event count, and watchdog state without mutation. Otherwise atomically set DND state, then arm or repair the exact workspace watchdog. DND controls delivery, not work.

Completion requires matching durable and Session state plus a verified `armed` or `unavailable` watchdog result and one acknowledgement.

## `resume notifications`

Accept no modifier. Follow Resume and briefing in `NOTIFICATION_POLICY.md`: atomically restore normal mode, relay each queued event once in one digest, and pause the workspace watchdog. Do not mutate substantive tasks.

## Shared active-portfolio scan

For commands that require it:

1. Re-read the workspace ledger through the verified backend, then merge exact candidates from the ledger, Session Task Set, and exhaustively paginated visible tasks.
2. Deduplicate exact host, thread, and client-thread IDs.
3. Exclude the Voice control task, internal agents, archived tasks, and terminal tasks unless a terminal result changes an active dependency.
4. Verify candidates with compact snapshots; read only unresolved candidates.
5. Prefer verified live state and preserve the last meaningful outcome.
6. Classify each active task once as `proceeding`, `waiting externally`, or `waiting on Chair`.
7. Report verification gaps rather than guessing.

## Pull-delivery accounting

`decisions` and `sync` are explicit pull. While DND remains active, mark only the exact queued events whose information is delivered as `relayed` with `explicit_pull` and one batch ID. If durable accounting fails, provide the requested verified information and warn that it may appear again.

## `decisions`

With no modifier, scan the active portfolio; accept an unambiguous scope after `with` or `--`. Report only tasks `waiting on Chair`, including task identity, requested decision, last confirmed outcome, deadline, and following action. Remain task/provider read-only except confirmed ledger reconciliation and pull accounting. Keep focus unchanged.

## `sync`

With no modifier, scan the active portfolio; accept an unambiguous scope after `with` or `--`. Reconcile verified state and report each active task once, grouped as `waiting on Chair`, `proceeding`, and `waiting externally`. Include title, identity, status, claim, last outcome, next action, and ownership. Do not message, refocus, approve, archive, or complete work tasks.

## `chair brief`

Accept an optional scope such as today, this week, a group, or practice growth after `with` or `--`. Route one visible task using `$vistage-chair-chief-of-staff` and its proactive-operations branch. Require a concise evidence-backed brief, no more than three priorities, canonical writeback, brain gardening, and the exact callback contract. Reuse a matching active brief task when safe; otherwise create one. This command authorizes preparation, not external action.

## `prepare next`

Accept an optional unambiguous meeting, member, group, or time scope after `with` or `--`. Route one visible task using `$vistage-chair-chief-of-staff` to identify and prepare the next consequential authorized conversation or event. Require live calendar verification when available, selective retrieval, a private preparation artifact, canonical writeback, and the exact callback contract. If no exact event can be resolved safely, the routed task asks for one clarification. This command authorizes preparation, not communication or calendar mutation.

## Completion criteria

Read-only commands verify every relevant candidate or name the exact limitation. Routed commands succeed only when one task owns the work, its reservation and identifiers are recorded, the callback contract is exact, and the workspace ledger reconciles through the canonical backend.
