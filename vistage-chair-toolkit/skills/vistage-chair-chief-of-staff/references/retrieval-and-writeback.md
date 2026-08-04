# Retrieval and Writeback

Use this branch before substantive retrieval, memory creation, reconciliation, or writeback.

## Retrieval ladder

Follow this order and stop when the task's completion criterion is supported:

1. Read root instructions, `START-HERE.md`, and the workspace manifest.
2. Load only the applicable boundaries, sources, and operating-profile sections.
3. Resolve the exact person, group, meeting, project, or scheduled operation.
4. Read its canonical record and linked open decisions or commitments.
5. Read recent relevant meetings, messages, or sources.
6. Read older history only to test a material pattern or answer a defined question.
7. Check the authoritative live system when freshness matters.
8. Record unresolved ambiguity rather than guessing.

Do not load the whole brain, treat a same-name match as identity, or continue searching without a decision-relevant reason after sufficient evidence exists.

## Evidence precedence

Use the source register first. In the absence of a declared rule, prefer:

1. an explicit current decision by the authorized person;
2. the authoritative live system for current operational state;
3. a direct dated source or contemporaneous note;
4. a current canonical record with provenance;
5. an older summary;
6. an inference, clearly labeled.

Newer is not automatically more authoritative. Preserve consequential prior state and source limitations.

## Memory classes

- **Fact:** directly supported by a source.
- **Observation:** something a named person or agent noticed.
- **Inference:** an interpretation that may explain evidence.
- **Decision:** a choice made by an authorized person.
- **Commitment:** an action with an owner and expected follow-through.
- **Preference:** a stable Chair-selected working choice within the configurable surface.
- **Question:** a useful unknown with a proposed source or learning occasion.

Never promote an inference to fact through repetition.

## Memory admission

Store an item only when all applicable answers are yes:

1. Will it likely matter to a future decision, relationship, preparation, or recurring operation?
2. Is retention authorized?
3. Can source and epistemic status be represented honestly?
4. Does it have one natural canonical home?
5. Does its expected value exceed its maintenance burden?

Do not store pleasantries, expired transient logistics, hidden reasoning, whole-system mirrors, or sensitive details merely because they are accessible.

## Minimum metadata

Use readable frontmatter when compatible with the workspace:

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

Use only maintainable fields. Recommended confidentiality values are `public`, `practice-internal`, `group-confidential`, `member-confidential`, `chair-private`, and `personal-private`.

For material facts, retain source, source date, capture date, and limitations through a direct link or source record.

## Writeback routing

- Entity fact or context -> canonical entity record.
- Decision -> decision record linked to its entity and source meeting.
- Commitment -> commitment record with owner, due date, state, next check, and success signal.
- Chair working preference -> `System/Operating-Profile.md`.
- Chair voice learning -> `System/Voice-Profile.md`.
- Recurring-operation choice or state -> `System/Automation-Registry.md`.
- Useful unknown -> `System/Learning-Agenda.md`.
- Structural problem -> `System/Brain-Health.md`.

Before modifying a record, resolve its canonical role and exact item in the verified backend, read it immediately before editing, check for newer conflicting work, make the narrowest coherent change, update meaningful metadata, refresh dependent views, and verify the result in that backend.

For a synchronized cloud folder, connector-native backend, unavailable backend, or storage conflict, read [storage-backends.md](storage-backends.md) completely before writeback. Never treat a local cache, staging directory, download, or outage draft as committed memory, and never switch canonical backends silently.

## Conflict handling

When records disagree:

1. Isolate each claim and its source date.
2. Apply declared authority and source limitations.
3. Resolve only when evidence is sufficient.
4. Preserve consequential history.
5. Record unresolved contradictions in `System/Brain-Health.md` and surface decision-relevant ones.

Never use last-write-wins for boundaries, decisions, member records, or user-edited profiles.

## Retrieval and writeback completion

This branch is complete when the exact entity and sufficient evidence are identified, every durable output has one canonical destination and provenance, every material write is verified in the canonical backend, dependent views are refreshed, conflicts are resolved or recorded, and no unnecessary private material was accessed or retained.
