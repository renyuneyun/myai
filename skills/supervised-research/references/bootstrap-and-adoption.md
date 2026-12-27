# Bootstrap and adoption

Read before creating a supervised-research program or adopting an existing project with another layout.

All living/frozen paths below live under `<record-dir>` (the `task-record` record directory `.task/` or `.task/<slug>/`), never at the workspace root.

## New program

1. Create the `task-record` record first (resolve its record root and add the short `AGENTS.md` pointer).
2. Seed `<record-dir>/PLAN.md` with the user's initial goals, scope, constraints, and decisions.
3. Write `<record-dir>/RESEARCH_BRIEF.md` from the template in `file-formats.md`: agreed goal, explicit working assumptions, current synthesis (may say "no findings yet"), decisions needed, and next step.
4. Create `<record-dir>/FEEDBACK_INBOX.md` with its header and an empty `## New feedback`; announce its exact path to the user.
5. Create `<record-dir>/EXPLORATIONS.md` if work branches or explorations are already planned; otherwise create it when the first parallel/abandoned exploration appears.
6. Start at `<record-dir>/iterations/001-...`.

## Existing program with another layout

- Inspect the existing goals, findings, feedback, and experiment docs before adding or changing files.
- Preserve legacy files in place. Synthesize current truth into `<record-dir>/RESEARCH_BRIEF.md` and `<record-dir>/PLAN.md` with links/pointers to them, and mark unknowns/gaps as Working assumptions rather than inventing facts.
- If feedback already exists elsewhere, copy pending comments verbatim into `<record-dir>/iterations/001-.../feedback.md` before pointing the user to canonical `<record-dir>/FEEDBACK_INBOX.md`.
- Register existing experiments/worktrees in `<record-dir>/EXPLORATIONS.md`; follow `explorations.md` for status and workspace rules.
- Move a legacy file only when its role clearly maps to a living or frozen file; record the move and a durable pointer in `<record-dir>/PLAN.md`. Old-layout docs remain historical evidence unless promoted into living files.
- Do not restructure user files just for neatness: pointer-based adoption can remain indefinitely.
- If a task-record already exists (including an older-format or wrong-root record), migrate it per `task-record` first.
