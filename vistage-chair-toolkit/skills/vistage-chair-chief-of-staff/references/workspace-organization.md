# Workspace Organization

Use this branch when adopting, structuring, indexing, repairing, or migrating the Chair's second brain.

## Organization contract

Apply three levels in order:

1. **Invariants:** one canonical home per durable item; provenance; explicit confidentiality; indexes as views; recoverable history; no silent overwrite, merge, move, or deletion.
2. **Defaults:** the bundled folders, operating files, indexes, filenames, and metadata.
3. **Preferences:** Chair-selected labels, presentation, review rhythms, and coherent alternative locations declared in the manifest.

A preference may alter a default but never an invariant.

## Canonical storage

The logical markdown tree is portable across local filesystems, synchronized cloud folders, and qualified connector-native storage. Storage residency and access mode do not change canonical domains, memory admission, provenance, or confidentiality.

When choosing, verifying, migrating, or recovering the backend, read [storage-backends.md](storage-backends.md) completely. Keep storage identity in the manifest and connection authority in the source register. A cache, export, staging directory, or synchronized replica is not a second canonical workspace.

## Workspace states

- `absent`: the root does not exist or contains no Chair material.
- `partial`: Chair material exists, but the operating contract is incomplete and no coherent equivalent is declared.
- `ready`: required operating files and canonical locations satisfy the bundled contract.
- `legacy_ready`: an established alternative structure is coherent, navigable, and declared through the manifest or `START-HERE.md`.
- `needs_repair`: ambiguity, conflicting canonical records, unsafe boundaries, or broken navigation makes reliable retrieval or writeback impossible.

Nonstandard does not mean broken. Use `legacy_ready` when adapters and declared equivalents make an existing system reliable.

Workspace structure and storage access are separate axes. A `ready` workspace may temporarily be `read_only`, `authentication_required`, `unreachable`, or `conflicted`; do not relabel its structure merely because access failed.

## Operating files

- `AGENTS.md` and `CLAUDE.md`: thin platform adapters pointing to `START-HERE.md`.
- `START-HERE.md`: human and agent navigation.
- `Dashboard.md`: current attention and near-term view.
- `System/Workspace-Manifest.md`: workspace identity, schema version, canonical locations, and declared equivalents.
- `System/Chair-Profile.md`: stable identity, practice, goals, and authorized context.
- `System/Operating-Profile.md`: configurable working preferences.
- `System/Voice-Profile.md`: evidence-backed Chair voice by audience.
- `System/Boundaries.md`: confidentiality, retention, and approvals.
- `System/Sources.md`: authority and source precedence.
- `System/Automation-Registry.md`: recurring-operation definitions and state.
- `System/Learning-Agenda.md`: useful unknowns and next evidence.
- `System/Opportunity-Backlog.md`: proposed proactive work and disposition.
- `System/Brain-Health.md`: structural findings requiring repair or review.

Adopt a clearly declared equivalent rather than creating a duplicate.

## Canonical domains

The portable default uses `Groups/`, `Members/`, `Meetings/`, `Commitments/`, `Practice/`, `ChairNet/`, `Life/`, `Inbox/`, `Sources/`, and `Archive/`. Each active domain has an `Index.md` when it contains or will contain canonical records.

Entity-scoped context must be discoverable from the canonical entity record even when detailed meetings, commitments, or sources live elsewhere. Indexes and dashboards point to canonical records; they do not carry independent current truth.

## Intake and archive flow

1. Capture unprocessed material in `Inbox/` or link to its authoritative system.
2. Classify its confidentiality, source, and likely canonical entity.
3. Extract only durable information that passes the memory-admission test.
4. Write it to one canonical home and add required navigation.
5. Preserve or archive the source according to retention boundaries.
6. Remove an inbox item only when its durable content and source disposition are accounted for.

Archive inactive history that remains useful. Do not archive unresolved commitments, active member issues, upcoming renewals, or evidence still needed for current work.

## Adoption and migration

Preserve an existing structure when it satisfies the invariants. Add thin adapters, a manifest, or indexes before proposing moves.

Before structural migration, show:

- exact current and proposed paths or connector locators;
- canonical-source changes;
- affected links and integrations;
- confidentiality implications;
- rollback method;
- unresolved ambiguity.

Apply an approved migration from a checkpoint, verify every target and link in the destination, update scheduled dependencies, and make the prior copy read-only or clearly non-canonical. Never leave both copies writable.

## Organization completion

Organization is complete when every active domain has a declared canonical location and navigation path, one verified canonical backend is recorded, no competing writable copy exists, existing coherent structures are preserved, invariants hold, and every proposed structural change is either verified after approval or recorded in `System/Brain-Health.md`.
