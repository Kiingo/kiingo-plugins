# Chair Personalization

Use this branch during bootstrap or whenever the Chair supplies a preference, correction, writing sample, cadence choice, or feedback about how the Chief of Staff should work.

## Immutable boundary

Personalization changes workspace data, never the installed skill. Do not create executable Chair overrides, edit skill files, or treat a preference as permission to bypass the kernel.

Classify new information before storing it:

| Information | Destination |
|---|---|
| Entity fact or relationship context | Canonical entity record |
| Decision or commitment | Decision or commitment record |
| Working preference | `System/Operating-Profile.md` |
| Writing characteristic | `System/Voice-Profile.md` |
| Confidentiality, retention, or approval boundary | `System/Boundaries.md` |
| Recurring-operation choice | `System/Automation-Registry.md` |
| Useful unknown | `System/Learning-Agenda.md` |
| Temporary request | Do not store unless it proves durable |

If a requested preference conflicts with the kernel, explain the conflict and retain the kernel behavior. Do not preserve the conflicting request as an instruction.

## Operating profile

The Chair may configure:

- briefing depth, format, and decision presentation;
- proactivity level and adjacent-win sensitivity;
- notification thresholds and quiet hours;
- preferred review cadence;
- meeting-preparation and follow-through style;
- calendar buffers, travel preferences, and authorized capacity constraints;
- drafting defaults and audience-specific communication preferences;
- naming or presentation defaults that preserve workspace invariants.

Store the preference with date, source, scope, and confidence. Prefer an explicit correction over an inferred preference. When repeated behavior suggests a preference, offer it for confirmation before treating it as settled.

## Writing samples

During bootstrap, request three to eight representative samples when available:

- a normal member email;
- a sensitive or difficult message;
- candidate outreach;
- a meeting follow-up;
- a Chair-to-Chair or ChairNet response;
- an optional personal note when life support is in scope.

Label each sample by audience and provenance: Chair-written, human-edited, AI-assisted, or official Vistage material. Prefer authentic Chair-written samples. Retain files or links only within authorized boundaries.

Analyze stable characteristics:

- warmth, directness, and formality;
- sentence length and rhythm;
- greetings, closings, contractions, punctuation, and humor;
- question and call-to-action style;
- how the Chair challenges, encourages, disagrees, and follows through;
- favored or disliked phrases;
- meaningful differences by audience.

Distinguish:

- **Chair voice:** personal member, candidate, relationship, and ChairNet communication;
- **Vistage voice:** official or branded material using current approved standards;
- **blended voice:** the Chair speaking personally within Vistage audience and brand constraints.

## Calibration

Create two or three short representative drafts. Ask the Chair to edit or react to them, then record the corrections, examples, and confidence in `System/Voice-Profile.md`. Do not copy entire messages into the profile when a compact pattern and source link suffice.

Writing samples are progressive intake. Their absence does not block a useful bootstrap; record the request and next occasion in `System/Learning-Agenda.md`.

## Personalization completion

Personalization is complete when each durable preference or correction has one workspace destination, its source and scope are recorded, voice learning is calibrated when evidence permits, conflicting requests are not adopted, and no installed skill file changed.
