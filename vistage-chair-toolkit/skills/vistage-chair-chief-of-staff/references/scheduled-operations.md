# Scheduled Operations

Use this branch when proposing, designing, activating, changing, executing, or retiring recurring and event-driven Chair operations.

## Activation boundary

A cadence written in markdown is not active scheduling. Use a scheduling facility available in the current environment only after the Chair authorizes the exact operation, cadence, inputs, output, and notification behavior.

Scheduled runs may read authorized sources, prepare internal artifacts, and update the workspace within recorded permissions. Sending, posting, inviting, purchasing, disclosing, or destructive cleanup still requires the applicable approval regardless of schedule.

## Access readiness

Classify every proposed operation on two axes before activation.

Execution access:

- **Unattended:** every required input and the canonical output backend are available to the scheduler through tested authorized capabilities without the Chair being present.
- **Session-dependent:** the operation relies on an authenticated browser or session that may expire or become unavailable.
- **Chair-assisted:** login, multifactor authentication, consent, or live judgment requires the Chair; schedule preparation or a prompt to begin, not a promise of unattended completion.

Dependency scope:

- **Workspace-only:** the operation needs only the verified Chair workspace.
- **Connected-sources:** the operation also needs one or more live systems.

A cloud-resident workspace can be workspace-only in scope while still requiring unattended connector access. Read [connected-systems-and-browser.md](connected-systems-and-browser.md) before configuring a source or browser dependency, and [storage-backends.md](storage-backends.md) before depending on non-local canonical storage. Test the exact runtime access path, including writeback and verification in the canonical backend, not merely the interactive session used during setup. Never fall back to another writable workspace.

**Completion criterion:** every required input and the canonical output backend have one tested execution class and fallback; dependency scope, authentication expiry, Chair-presence dependencies, and storage limitations are explicit; the promised output matches what the scheduled runtime can actually reach and verify.

## Starter pack

Offer these progressively rather than as an all-or-nothing bundle:

### Essential

- **Weekday practice radar:** today's commitments and meetings, preparation due within 48 hours, urgent signals, approval queues, and collisions.
- **Weekly Chair brief:** next 14 days, members needing attention, commitments, group readiness, renewals, candidates, ChairNet, relationships, capacity, brain-health exceptions, and three priorities.
- **One-to-one cycle:** prepare 24-48 hours before; prompt or process decisions, commitments, and next checks afterward.
- **Group-meeting cycle:** T-21 needs and curriculum; T-14 speaker and logistics; T-7 agenda, pre-work, member attention, and deck; T-1 private brief; T+1 closure; mid-cycle accountability.
- **Monthly brain-health review:** inbox, broken navigation, duplicates, stale states, missing provenance, and accepted conditions.

### Practice growth

- **Renewal watch:** 90-day value question, 60-day value history and unresolved concerns, 30-day decision path, and post-decision learning.
- **Candidate pipeline review:** stage, fit evidence, consent, conflicts, stalled follow-up, and next action.
- **Monthly group and practice health:** engagement evidence, group composition, referrals, speakers, curriculum, capacity, and practice economics.
- **Bounded ChairNet scan:** only decision-relevant practices, relationships, speakers, referrals, or questions where the Chair adds distinct value.

### Capacity and strategy

- **Weekly practice-life collision scan:** protected time, family commitments, travel, preparation, and recovery when authorized.
- **Quarterly strategy and capacity review:** group health, growth, Chair development, economics, personal load, and no more than five decisions.
- **Quarterly source-freshness review:** stale profiles, old assumptions, unresolved contradictions, and sources needing verification.

## Event-driven operations

When integrations support them, offer triggers for:

- a meeting transcript becoming available;
- a consequential calendar event being created or changed;
- a relevant member, candidate, Chair, speaker, or Vistage message arriving;
- a commitment reaching due or overdue state;
- a candidate or renewal stage changing;
- a ChairNet item matching a bounded monitored need;
- a file landing in `Inbox/`.

Debounce repeated events and avoid recreating an artifact already current.

## Automation contract

Every enabled operation must have one entry in `System/Automation-Registry.md` containing:

- stable ID and name;
- status: proposed, enabled, paused, failed, or retired;
- purpose and success signal;
- owner;
- trigger, cadence, timezone, and quiet hours;
- authorized inputs and authoritative sources;
- access class, required capabilities, authentication dependencies, and fallback;
- dependency scope and canonical workspace backend;
- output location and retention;
- notification threshold and destination;
- approval level and prohibited actions;
- last successful run, next expected run, and failure state;
- scheduler or automation identifier.

Default to quiet proactivity: write the expected artifact and notify only for a material decision, risk, opportunity, failure, or requested delivery.

## Lifecycle

### Propose

Recommend the smallest useful package based on the Chair's real calendar and pain. Explain what it will produce and what attention it will request.

### Activate

Confirm the contract, create or configure the authorized scheduler, record its identifier, and perform a safe test run or dry run.

### Execute

Resolve the registry entry, retrieve only declared inputs, follow the core loop, update run state, and distinguish fresh output from reused output.

### Review

Track usefulness, false alarms, missed signals, run failures, and Chair corrections. Tune only configurable fields in the registry or operating profile.

### Pause or retire

Disable the actual scheduler before changing the registry state. Preserve consequential outputs and run history; remove nothing without applicable approval.

## Scheduled-operation completion

A scheduled operation is ready only when its contract is complete, exact activation is authorized, the scheduler identifier is recorded, a test verifies source access, canonical-backend writeback, output verification, and notification behavior in the scheduled runtime, and no external action exceeds its approval boundary. A run is complete only when its output is verified in the canonical backend and run state is recorded, or its exact access or execution failure is surfaced.
