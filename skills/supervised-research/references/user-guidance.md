# User guidance

`<record-dir>/USER_GUIDANCE.md` is the durable, user-owned record of the user's own goals, preferences, constraints, working style, and standing instructions. The agent consults it at intake, planning, reconciliation, review formatting, and direction changes.

It does not replace `<record-dir>/PLAN.md` (agent-maintained operational decisions/scope), `<record-dir>/RESEARCH_BRIEF.md` (current synthesis + `Needs your attention` review surface), or `<record-dir>/FEEDBACK_INBOX.md` (transient incoming feedback).

## Easy maintenance for the user

- Keep it plain Markdown and short: only durable goals/preferences/constraints/standing instructions belong here. Routine iteration feedback goes to `FEEDBACK_INBOX.md` and frozen iteration packets; do not copy it all into this file.
- The user may edit the current sections directly at any time, in their own wording, without a rigid format. The agent reads the whole file every iteration and preserves user edits and wording.
- The agent records explicit user updates normally by appending a bullet in the appropriate current section with a stable ID, date, and source pointer (`UG-001`, ...). For a change or withdrawal, update/replace the active bullet (or mark the old one `[superseded by UG-xxx]`), add a history entry preserving the old wording and the reason/source, and update relevant `PLAN.md` decisions. Do not duplicate active guidance in history.
- Before appending, re-read the file and preserve concurrent user edits; never overwrite or delete user text. If the user already edited an entry directly, keep their text as authoritative current guidance and record any direction-affecting change in the iteration report/`PLAN.md`.
- If the user leaves a freeform note, preserve it and normalize only by appending a referenced entry; do not silently rewrite it.
- Never silently resolve a disagreement or regression by editing `USER_GUIDANCE.md`; append only user-backed entries (or leave the conflict in the brief `Needs your attention` queue).
- Adoption: if a legacy user-owned goals/preferences file exists, either move its content into `USER_GUIDANCE.md` once (record old path; pointer stub only if needed) or keep that file in place as the single authoritative source and link it from `USER_GUIDANCE.md`; never copy the full text into both.

## Consultation and disagreements

- `USER_GUIDANCE.md` is authoritative for the user's stated intent/preferences; `PLAN.md`/`PROGRESS.md` are authoritative for operational plan/state/decisions. They should agree; surface conflicts instead of silently resolving them.
- If guidance conflicts internally, with `PLAN.md`, with evidence, or with older legacy docs: document both sides with dates/sources as a timestamped `RESEARCH_BRIEF.md` `Needs your attention` item (context, question, options, recommendation, safe default, status, details pointer) and mirror it in the review message; do not edit the user file; keep other safe threads moving.
- The user may override evidence: record a `user-directed` decision in `PLAN.md` with risk/revisit condition, keep evidence linked, and surface later regressions at the next checkpoint. If the user then amends a preference, append/update the guidance entry with a pointer to the superseded one.
- Follow `task-record` for ownership/lease escalation; content/guidance disagreements use the brief `Needs your attention` queue, not a whole-record freeze.

## Template

```markdown
# User guidance — <program>

User-owned. Edit freely or add notes below; the agent consults this file, preserves your wording/edits, and records updates from your input.

## Goals
- <current goal> (UG-001; YYYY-MM-DD; source: ...)

## Preferences, constraints, working style
- <current preference> (UG-002; YYYY-MM-DD; source: ...)

## Standing instructions
- <current standing instruction> (UG-003; YYYY-MM-DD; source: ...)

## Superseded / history
- YYYY-MM-DD (UG-004; supersedes UG-001; source: ...): changed from "<old wording>" to "<new wording>"
```
