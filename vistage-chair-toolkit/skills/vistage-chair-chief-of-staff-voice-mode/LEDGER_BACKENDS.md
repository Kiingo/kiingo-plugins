# Vistage Chair Voice Ledger Backends

Read this file completely whenever Voice activation, dispatch, callback delivery, DND watchdog work, restore, or migration depends on a non-local, synchronized, connector-native, or uncertain Chair workspace. This file is the Voice-specific coordination layer; the general second-brain storage contract remains `vistage-chair-chief-of-staff/references/storage-backends.md`.

## Backend model

The Voice ledger has one logical identity:

`System/Voice-Mode/TASKS.md`

The runtime may reach that ledger through one of two access modes:

- `filesystem`: local folder, mounted drive, or cloud-resident folder synchronized to a local path;
- `connector`: direct cloud connector access.

Only one mode is canonical for the current workspace. A downloaded copy, local cache, sync replica, staged folder, or backup is not a second ledger.

## Qualification gate

Voice Mode can write only when the selected backend supports the ledger's consistency needs.

Filesystem access qualifies when `scripts/voice_ledger.py inspect` succeeds and the ledger directory supports sibling lock creation, SHA-256 comparison, and atomic replace.

Cloud residency reached through filesystem access qualifies only when filesystem access qualifies and the sync client shows no conflict files, offline placeholders, upload backlog, or ambiguous second-writer state for the workspace or ledger directory.

Connector-native access qualifies only when the connector or adapter can:

- resolve the same ledger by stable item ID or exact logical path;
- read content and stable metadata immediately before editing;
- perform a conditional update against the observed revision or equivalent compare-and-swap token;
- fail on conflict rather than last-write-wins;
- re-read the item after writing and verify content, identity, and metadata;
- expose enough account, container, root, and permission data to verify the workspace boundary;
- run with the same access in scheduled watchdog execution.

Recoverable version history alone is not enough for live Voice coordination. If conditional update is unavailable, connector-native Voice ledger writes fail closed.

## Activation

Resolve the Chair workspace through the Chief of Staff storage contract first. Normal Voice dispatch requires:

- structural state `ready` or `legacy_ready`;
- storage access state `reachable`;
- one canonical ledger identity at `System/Voice-Mode/TASKS.md`;
- a qualified backend for the required operation;
- no unresolved sync conflict, duplicate ledger, or competing live writer.

If the canonical workspace is `read_only`, `authentication_required`, `unreachable`, or `conflicted`, Voice may perform bounded live read-only help, but it must not dispatch duplicate-sensitive work, arm DND, or claim notification durability until access is restored.

## Write protocols

For filesystem access, use `scripts/voice_ledger.py` for inspect, init, validate, hash, and replace. The script is the filesystem adapter only; never pass a connector locator to it.

For cloud residency reached through filesystem access, verify local sync health immediately before and after replacement. A successful local replace is not complete until the sync client has no visible conflict or pending-upload signal for the ledger.

For connector-native access, use a dedicated connector ledger adapter. The adapter must read the current item, apply one logical transition, conditionally replace the same item, and re-read the result. Store provider revisions in Session evidence or adapter results, not inside the ledger content; many providers change the revision because the content changed.

Never hold a ledger lock or remote revision token across task, provider, automation, or user interaction. Re-read and retry from current state instead.

## Delegation contract fields

Every delegated task or watchdog prompt must include:

- workspace ID;
- canonical residency;
- access mode;
- provider and account or context when applicable;
- human-visible workspace location;
- filesystem root when access mode is filesystem, otherwise `none`;
- ledger logical path;
- ledger access method;
- stable connector item ID when access mode is connector, otherwise `none`.

These fields let workers read live notification state without guessing which cloud copy is authoritative.

## Restore and split-brain recovery

Treat restore, migration, second-machine activation, sync conflict, duplicate ledger, or changed provider root as a split-brain risk until proven otherwise.

Recovery must inventory every candidate ledger, compare workspace ID, logical path, writer source, updated time, queued events, open tasks, reservations, and watchdog identity, then choose or merge under Chair-approved recovery rules. Never choose a ledger solely by newest timestamp.

After recovery, mark noncanonical copies read-only, archived, or explicitly stale. The DND watchdog must be paused or rearmed against the surviving canonical ledger.

## Completion criterion

Ledger-backend work is complete only when the canonical ledger identity, backend, access state, writer, hash or revision evidence, sync state when applicable, and watchdog scheduled access are verified, or the exact fail-closed limitation is recorded and reported.
