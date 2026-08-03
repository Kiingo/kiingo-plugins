# Bootstrap

Use this branch only when the intended Chair workspace is absent, partial, or explicitly being rebuilt.

## Objective

Reach minimum useful memory quickly, then deepen the operating profile, voice, and recurring operations progressively. Bootstrap from evidence and preserve prior investment.

## 1. Confirm the root

Confirm that the folder is intended for the Chair's practice-and-life workspace. If it is temporary, broadly shared, generated, or unrelated, obtain the intended root before writing.

Inventory an existing target with `inspect_workspace.py`. Account for every top-level item and classify coherent alternatives as possible declared equivalents rather than clutter.

**Completion criterion:** one safe root is confirmed, every existing top-level item is inventoried, and the target is not a filesystem root, home directory, or unrelated project.

## 2. Establish boundaries

Resolve before importing sensitive material:

- one Chair or a multi-Chair practice;
- Chair-only, human-Chief-of-Staff shared, or mixed audience;
- separate permissioned roots for personal or highly sensitive material;
- prohibited retention and deletion requirements;
- external-action approvals;
- authoritative calendar, email, member, candidate, financial, document, and file systems;
- which systems may be connected, must be used through a visible browser, or are prohibited by policy.

Record confirmed answers in `System/Boundaries.md` and sources in `System/Sources.md`. Record unknowns; do not invent sensitive defaults.

**Completion criterion:** audience, sensitive zones, retention prohibitions, approval boundaries, and authoritative systems are confirmed or explicitly unresolved.

## 3. Request evidence

Ask for the smallest useful set first:

- current group and member roster;
- next 30 days of calendar or authorized access;
- recent agendas, decks, follow-ups, and one-to-one notes;
- open commitments;
- candidates and renewals;
- curriculum and speaker plan;
- authorized personal planning material;
- three to eight representative Chair writing samples.

Accept files, authorized systems, pasted text, or verbal answers. Register source date, scope, authority, and limitations. Link to live systems when copying would create a stale duplicate.

When a high-value source is unavailable, offer to establish access after the first priorities are known. Do not turn evidence intake into a mandatory technology setup exercise.

Writing samples are optional for initial usefulness. If supplied, read [chair-personalization.md](chair-personalization.md) before deriving or storing voice characteristics.

**Completion criterion:** available evidence is registered, its authority is known, writing-sample status is recorded, and missing evidence is ranked by near-term usefulness.

## 4. Interview progressively

Ask no more than three focused questions per round. Begin with:

1. What consequential meetings or deadlines are next?
2. Which members, relationships, or personal matters need attention now?
3. What would make the Chief of Staff useful this week?

Later rounds may establish facilitation style, briefing preferences, desired proactivity, recruiting goals, practice economics, family boundaries, travel, aspirations, and recurring-operation appetite.

Reflect evidence already found and ask only for correction or missing judgment. Put deferred questions in `System/Learning-Agenda.md`.

**Completion criterion:** the Chair has supplied only the judgment required for the first useful state, and every deferred question has a recorded evidence source or learning occasion.

## 5. Establish useful access

Read [connected-systems-and-browser.md](connected-systems-and-browser.md) completely. Select no more than three access paths that materially improve the Chair's near-term work, normally calendar, email, and working documents or files.

Apply that reference's just-in-time connection process and completion criterion to every selected source. Apply its Vistage systems and email rules to any `VistageChair.com` mailbox; do not assume connector access or attempt to bypass an organizational restriction.

Access setup is progressive and optional. A declined, blocked, or deferred connection must not prevent creation of the first useful workspace state.

**Completion criterion:** every near-term source has a verified access path or a recorded limitation and next step; each attempted connection was tested harmlessly; no secret or credential was requested or retained.

## 6. Initialize or adopt

Read [workspace-organization.md](workspace-organization.md) completely. Run `initialize_workspace.py --target <path>` first as a dry run, verify the plan, then apply only when appropriate. The script copies missing assets and never overwrites.

For an existing workspace, declare coherent equivalent locations in `System/Workspace-Manifest.md`; add thin adapters and indexes before proposing moves. Instantiate entity templates only for evidence-backed entities.

**Completion criterion:** minimum operating files or declared equivalents exist, canonical domains are navigable from `START-HERE.md`, and no prior file was overwritten or silently moved.

## 7. Build the first useful state

Populate only confirmed information needed to answer:

- What matters next?
- Who needs attention?
- What is committed or waiting?
- Which practice and personal constraints matter?
- What is unknown?
- Where did each answer come from?

Create the operating profile from explicit preferences. When writing samples exist, create `System/Voice-Profile.md`, produce two or three calibration drafts, and record the Chair's corrections. Label observations and inferences.

**Completion criterion:** the workspace supports an evidence-backed near-term brief, every populated claim has an honest status, and voice is either calibrated or recorded as pending without blocking use.

## 8. Offer recurring operations

Read [scheduled-operations.md](scheduled-operations.md) completely. Recommend only the smallest useful starter package based on the Chair's calendar and pain. Explain outputs, attention requested, and activation requirements.

Do not activate anything implicitly. Record proposed, accepted, declined, or deferred operations in `System/Automation-Registry.md`.

**Completion criterion:** the Chair sees a bounded recurring-operations recommendation, every disposition is recorded, and each enabled operation has an authorized complete contract and verified scheduler identifier.

## 9. Validate and brief

Run `validate_workspace.py --target <path> --json`. Fix safe scaffold defects and record ambiguous problems in `System/Brain-Health.md`. Update the manifest classification, inspection date, validation date, declared equivalents, and known limitations to match the verified result.

Brief the Chair on what was adopted or created, what the workspace knows, near-term priorities, access status, voice-calibration status, recurring-operation status, material unknowns, and decisions still needed.

**Completion criterion:** validation has no unaccounted critical finding, the Chair can correct the initial model, and the next session can retrieve useful context without repeating intake.
