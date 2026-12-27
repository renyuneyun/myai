# User guidance

`<record-dir>/USER_GUIDANCE.md` is the durable, user-owned record of the user's own goals, preferences, constraints, working style, and standing instructions. The agent consults it at intake, planning, reconciliation, review formatting, and direction changes.

It does not replace `<record-dir>/PLAN.md` (agent-maintained operational decisions/scope), `<record-dir>/RESEARCH_BRIEF.md` (current synthesis + decision queue), or `<record-dir>/FEEDBACK_INBOX.md` (transient incoming feedback).

## Ownership and update rules

- The user owns the file and may edit it directly at any time. Read it every iteration and preserve user edits and wording.
- The agent normally appends dated entries with stable IDs (e.g. `UG-001`), source (inbox/chat/meeting/file/iteration), and the user's statement (verbatim or clearly marked faithful paraphrase). Do not rewrite or summarize away existing user text.
- When the user changes, narrows, or withdraws a goal/preference, append a new dated entry with `supersedes: UG-xxx` (or a conflict note) and update relevant `PLAN.md` decisions. Marking the old entry `[superseded by UG-xxx]` is fine when intent is clear; never delete old entries silently.
- If the user edits existing text directly, respect the edit; record any direction-affecting change in the iteration report/PLAN and do not revert it.
- Never silently resolve a disagreement or regression by editing `USER_GUIDANCE.md`. Only append entries backed by explicit user input (or leave a clearly marked agent note/quotation pointer).
- Adoption: if a legacy user-owned goals/preferences file exists, either move its content into `USER_GUIDANCE.md` once (record old path; pointer stub only if needed) or keep that file in place as the single authoritative source and link it from `USER_GUIDANCE.md`; never copy the full text into both.

## Consultation and disagreements

- `USER_GUIDANCE.md` is authoritative for the user's stated intent/preferences; `PLAN.md`/`PROGRESS.md` are authoritative for operational plan/state/decisions. They should agree; surface conflicts instead of silently resolving them.
- If guidance conflicts internally, with `PLAN.md`, with evidence, or with older legacy docs: document both sides with dates/sources in the `RESEARCH_BRIEF.md` decision queue and review message, include a recommendation and safe default, do not edit the user file, and keep other safe threads moving.
- The user may override evidence: record a `user-directed` decision in `PLAN.md` with risk/revisit condition, keep evidence linked, and surface later regressions at the next checkpoint. If the user then amends a preference, append the new guidance entry with a pointer to the superseded one.
- Follow `task-record` for ownership/lease escalation; content/guidance disagreements use the brief decision queue, not a whole-record freeze.

## Template

```markdown
# User guidance — <program>

User-owned. The agent consults this file; append dated entries from user input, mark superseded entries with pointers, and never silently rewrite or delete user text.

## Current goals

## Preferences, constraints, working style

## Standing instructions

## Append log

- 2026-12-27T... (UG-001; source: FEEDBACK_INBOX.md; iteration 001): <user statement> [supersedes: UG-000]
```
