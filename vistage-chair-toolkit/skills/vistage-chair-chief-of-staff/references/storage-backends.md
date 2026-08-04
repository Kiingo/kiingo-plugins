# Storage Backends

Use this branch when selecting, verifying, initializing, accessing, migrating, or recovering the canonical Chair workspace outside a confirmed local-only filesystem root; when a synchronized cloud folder or storage connector may be used; or when canonical storage access is unavailable or conflicted.

## Storage model

Resolve two independent properties:

- **Canonical residency:** `local` or `cloud` identifies where the authoritative copy lives.
- **Access mode:** `filesystem` or `connector` identifies how the current runtime reaches it.

A OneDrive, Dropbox, Google Drive, or similar folder synchronized onto the computer is `cloud` residency with `filesystem` access. A SharePoint or OneDrive folder reached through an authorized API is `cloud` residency with `connector` access. Keep the logical markdown tree and canonical-memory rules identical across backends.

Never maintain two writable canonical copies. A local cache, download, staging directory, export, or synchronized replica is an access mechanism or temporary derivative, not another source of truth.

## Discover candidates

Before asking where the brain should live:

1. Inspect native filesystem access, recognizable synchronized cloud roots, current connector or app capabilities, and authenticated storage accounts available in the current environment.
2. When production Kiingo MCP is configured or required, use its `help` and authenticated-source methods to discover current modules and accounts; do not substitute a limited demo surface.
3. Separate five states for each candidate: available capability, stored authentication, live read access, authorized write access, and fitness as a canonical backend. One state never proves the next.
4. Harmlessly verify the exact account and context by listing a root, site, library, drive, or selected folder. Do not create or delete a test item merely to prove access.
5. Offer only candidates whose audience and retention controls can satisfy the Chair's boundaries. List unavailable or limited options only when their fallback changes the decision.

Do not hard-code a provider roster. Discover Dropbox, Box, Google Drive, OneDrive, SharePoint, or another provider only when the current environment exposes it.

**Completion criterion:** every offered destination has an exact account or context, live-read result, known write boundary, audience model, access mode, and material limitation; unavailable or ambiguous accounts are not presented as ready.

## Qualify a canonical backend

A filesystem path qualifies when the runtime can enumerate, read, create, update, and verify the logical tree without unsafe synchronization state.

A connector-native backend qualifies only when its available methods can:

- enumerate the exact root and distinguish files from folders;
- read exact content and stable item metadata;
- create folders and files without overwriting;
- update an existing file without creating an ambiguous duplicate;
- detect a conflicting revision or provide recoverable version history;
- move or rename when approved;
- preserve or recover deleted history under the declared retention policy;
- identify the account, container, root, and relevant permission boundary;
- return enough metadata to verify each material write;
- operate in the scheduled runtime when an enabled operation depends on it.

Classify a candidate as `qualified`, `limited`, or `unsuitable`. A limited connector may remain an evidence source, export destination, or Chair-assisted fallback; do not silently promote it to canonical storage. A locally synchronized provider folder may qualify through filesystem access even when its direct connector does not.

**Completion criterion:** the selected backend satisfies every capability required by current writeback, gardening, recovery, sharing, and scheduled-operation contracts, or each unsupported operation is explicitly prohibited and does not undermine canonical memory.

## Ask for the storage decision

Present the verified choices in Chair language, including the practical sharing and device implications. Ask no more than three questions in one round:

1. Should the canonical brain live locally or in the cloud?
2. If cloud, which verified provider and account or organizational context should hold it?
3. Should the root be Chair-only, shared with named staff, or split into separately permissioned roots?

Recommend from the evidence: a private user-owned drive may fit one Chair; an organization-owned site or library may fit authorized staff collaboration; local storage may fit device-only control. State limitations without requiring the Chair to understand connector terminology.

If the Chair declines or defers cloud setup, initialize locally when authorized and record cloud migration as deferred. Do not block the first useful state.

**Completion criterion:** the Chair has selected or explicitly deferred canonical residency, provider and account when applicable, audience, and separately permissioned roots; no storage write occurred before the exact target was confirmed.

## Workspace locator

Record storage identity only in `System/Workspace-Manifest.md`:

- canonical residency;
- access mode;
- provider;
- non-secret account or context label;
- stable container ID when applicable;
- root locator: resolved path for filesystem access or stable provider root ID plus a human-visible location for connector access;
- intended audience;
- access state and last verification date;
- conflict signal and recovery method;
- scheduled-runtime access.

Record connection authority, permissions, authentication dependencies, freshness, and fallbacks in `System/Sources.md`. Never store passwords, tokens, cookies, security codes, consent artifacts, or recovery secrets in either file.

The manifest is inside the workspace and cannot locate itself on first contact. Preserve a non-secret external pointer through the scoped project, explicit user-supplied locator, or trusted platform configuration. If no pointer exists, search for the manifest only within the Chair-selected account and container, then verify its workspace ID and audience before use. Do not select among duplicate manifests by recency alone.

## Filesystem access

For local residency or a synchronized cloud folder:

1. Resolve the absolute root and verify it is not a filesystem root, home directory, temporary directory, generated project, or unrelated folder.
2. For synchronized storage, inspect visible conflict files, sync errors, offline-only placeholders, and whether writes have finished uploading before reporting completion.
3. Run the bundled inspect, initialize, and validate scripts against the exact path. The scripts are filesystem-only.
4. Record cloud residency even though the access mode is filesystem; do not misclassify a synchronized cloud folder as local residency.

When synchronization state is ambiguous, stop canonical writeback, preserve the proposed narrow change, and reconcile before writing. Never resolve a sync conflict by choosing the newest timestamp automatically.

## Connector-native access

Use the verified connector for ordinary selective retrieval and writeback. Do not download the whole brain for a narrow task.

For initialization:

1. Inventory the exact remote target and account for every existing top-level item.
2. Generate the scaffold in a task-scoped temporary filesystem directory with `initialize_workspace.py` in dry-run mode, inspect the plan, then apply it only to the staging directory.
3. Populate the manifest with the confirmed remote locator and storage contract before upload.
4. Preview the exact remote folders and files to be created.
5. After authorization, create only missing folders and upload only missing files with fail-on-conflict behavior and stable idempotency. Never use replace during initialization.
6. Re-list the remote root, read back material operating files, and compare returned metadata or hashes with the staged content.
7. Materialize a task-scoped read-only snapshot when full validation is required, run `validate_workspace.py` against that snapshot, and treat connector access state separately from the snapshot's filesystem reachability.
8. Remove transient staged content after verification when safe and permitted; never retain it as a competing brain.

For each connector-native update:

1. Resolve the stable item and logical canonical path.
2. Read its content and current revision signal immediately before editing.
3. Make the narrowest coherent change.
4. Recheck the revision before replacement when the connector permits; if it changed, stop and reconcile.
5. Write to the same canonical item or exact logical path without creating a duplicate.
6. Re-read the result and verify content, identity, revision metadata, and dependent views.

When the connector cannot condition a write on the observed revision, require recoverable version history and treat concurrent human editing as a declared limitation. Do not claim conflict-safe multi-writer operation without evidence.

## Access states and outages

Track storage access separately from structural workspace state:

- `reachable`: required reads and authorized writes are available;
- `read_only`: reads work but required writes do not;
- `authentication_required`: the selected account needs the Chair or an administrator;
- `unreachable`: the runtime cannot reach the canonical root;
- `conflicted`: duplicate, revision, or synchronization state makes safe writeback ambiguous.

If canonical storage is not writable, complete useful read-only work and produce a clearly labeled pending patch or draft outside durable memory. Do not write it into another workspace, present it as committed, or silently switch backends. Re-read the canonical record and reconcile before later application.

## Migration and recovery

Changing canonical residency, provider, account, container, root, or writable access path is a structural migration. Apply [workspace-organization.md](workspace-organization.md) and [permissions-and-confidentiality.md](permissions-and-confidentiality.md).

Before migration, show the current and proposed locators, audience and confidentiality effects, inventory, conflicts, version or checkpoint, integrations and scheduled operations affected, cutover rule, rollback method, and disposition of the old copy. After approval, copy from a verified checkpoint, validate the destination, update the locator, test scheduled access, and make the old copy read-only or clearly non-canonical. Never leave both copies writable.

Recover from provider history, a verified checkpoint, or an approved backup into a separate comparison location first. Reconcile before replacing canonical content.

## Storage completion

Storage work is complete only when one canonical backend and root are verified; residency, access mode, account, audience, access state, conflict signal, recovery method, and scheduled availability are recorded; every created or modified item is verified in that backend; no competing writable copy exists; and every limitation has an owner or next step.
