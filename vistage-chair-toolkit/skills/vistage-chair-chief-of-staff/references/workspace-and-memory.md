# Workspace and Memory

Use this reference when retrieving, creating, updating, reconciling, or structuring the second brain.

## Contents

- [Canonical model](#canonical-model)
- [Root operating files](#root-operating-files)
- [Memory classes](#memory-classes)
- [Memory admission test](#memory-admission-test)
- [Minimum metadata](#minimum-metadata)
- [Provenance](#provenance)
- [Writeback](#writeback)
- [Conflict handling](#conflict-handling)
- [Personal and shared access](#personal-and-shared-access)
- [Session close](#session-close)

## Canonical model

The skill carries the operating method. The Chair workspace carries instance-specific memory. Keep the workspace vendor-neutral so Codex, Claude Cowork, and the Chair can use the same source of truth.

Use entity-scoped locations. A member's profile, history, source links, and relevant relationship context should be discoverable from the member's canonical record even when detailed meeting notes live elsewhere.

Indexes and dashboards are views. Do not let them become competing authoritative records.

## Root operating files

- `AGENTS.md`: thin Codex adapter; point to `START-HERE.md` and verified policies.
- `CLAUDE.md`: thin Claude adapter; point to the same canonical files.
- `START-HERE.md`: navigation, authoritative locations, and workspace state.
- `Dashboard.md`: current priorities, near-term events, attention, and waiting-for items.
- `System/Chair-Profile.md`: stable Chair identity and goals.
- `System/Preferences.md`: learned working preferences and corrections.
- `System/Boundaries.md`: audience, confidentiality, retention, and approvals.
- `System/Sources.md`: authoritative systems and evidence provenance.
- `System/Learning-Agenda.md`: useful unknowns and next evidence.
- `System/Opportunity-Backlog.md`: proposed proactive work and its disposition.
- `System/Brain-Health.md`: structural findings requiring repair or review.

Adopt equivalent existing files rather than creating duplicates.

## Memory classes

Label information by epistemic type:

- **Fact:** directly supported by a source.
- **Observation:** something the Chair, member, or agent noticed.
- **Inference:** an interpretation that may explain evidence.
- **Decision:** a choice made by an authorized person.
- **Commitment:** an action with an owner and expected follow-up.
- **Preference:** a stable instruction or working choice from the Chair.
- **Question:** a useful unknown with a proposed source or occasion for learning.

Never promote an inference to fact through repetition. Preserve who observed or decided something.

## Memory admission test

Store information only when all applicable answers are yes:

1. Is it likely to matter in a future decision, relationship, preparation, or workflow?
2. Is it appropriate to retain under the workspace boundaries?
3. Can its source or status be represented honestly?
4. Does it have one natural canonical home?
5. Will storing it create more value than maintenance burden?

Do not store pleasantries, transient logistics after they expire, hidden reasoning, or sensitive details merely because they were available.

## Minimum metadata

Use readable YAML frontmatter when the existing workspace supports it:

```yaml
---
type: member
status: active
confidentiality: member-confidential
created: YYYY-MM-DD
updated: YYYY-MM-DD
last_reviewed: YYYY-MM-DD
---
```

Use only fields the workspace can maintain. Do not add decorative metadata.

Recommended confidentiality values:

- `public`
- `practice-internal`
- `group-confidential`
- `member-confidential`
- `chair-private`
- `personal-private`

## Provenance

For material facts, record source, source date, capture date, and limitations. Prefer a link to the authoritative file, system, email, meeting, or session.

When a fact changes, update the canonical current field and preserve consequential prior state in history. Mark superseded material; do not silently erase decision history.

## Writeback

Before modifying a note:

1. Resolve the canonical file.
2. Read its current contents immediately before editing.
3. Check for conflicting newer edits or ambiguous same-name notes.
4. Make the narrowest coherent change.
5. Update `updated` or review metadata only when meaningful.
6. Update linked commitments, decisions, or dashboards as views.
7. Re-read the affected section and verify links.

For uncertain facts, add a labeled question or inference rather than editing a settled field.

## Conflict handling

When files disagree:

1. Identify each claim and its source date.
2. Determine whether one source is authoritative or merely newer.
3. Resolve only when evidence is sufficient.
4. Preserve consequential history.
5. Record unresolved contradictions in `System/Brain-Health.md` and, when decision-relevant, surface them to the Chair.

Do not use last-write-wins for user-edited profiles, member records, boundaries, or decisions.

## Personal and shared access

Folder hierarchy is not access control. If a human Chief of Staff or collaborator should not see member-sensitive or personal information, keep that material in a separately permissioned root. Link only to an access-safe summary from the shared workspace.

## Session close

After substantive work, ensure:

- new decisions and commitments are canonical;
- touched entity records link to the relevant work;
- stale views are refreshed;
- durable preferences and corrections are captured;
- transient work remains outside durable memory;
- the Chair can inspect every material write.
