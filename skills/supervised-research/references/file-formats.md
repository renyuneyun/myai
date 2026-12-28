# File formats and templates

All paths below are under `<record-dir>` (`.task/` or `.task/<slug>/`, from `task-record`), never the workspace root. Use these skeletons when creating or updating the living and frozen files. `PLAN.md`, `PROGRESS.md`, `NOTES.md`, and source indexing follow `task-record` and `research-rules`.

## `<record-dir>/USER_GUIDANCE.md`

See `user-guidance.md` for ownership/update rules and the template.

## `<record-dir>/RESEARCH_BRIEF.md`

One-page target, updated every iteration; on conflict, `PLAN.md`/`PROGRESS.md` win and the brief is corrected.

```markdown
# Research brief — <program>
Updated: <timestamp>
Status: <one line>
## Agreed goal
## Working assumptions
- <explicit assumption> — why assumed; how to test/reverse
## Current synthesis / findings
- <finding with evidence link>
## Decisions needed from you
- <decision>: context; options; recommendation; safe default; agent <proceeding on safe default as reversible assumption | waiting>
## Next step
## Pointers
- User guidance: USER_GUIDANCE.md
- Feedback inbox: FEEDBACK_INBOX.md
```

## Review message to the user

Clearly mark the major points, and put items needing attention first (decisions, blockers, open questions). Then give concise sections for direction, delta/evidence, next step, and pointers/paths. The same clearly marked structure applies in chat replies and `RESEARCH_BRIEF.md`; report routine work without asking approval and keep logs/evidence linked rather than dumped.

## `<record-dir>/FEEDBACK_INBOX.md`

Freeform append surface for the user; announce this path in every review message.

```markdown
# Feedback inbox

Write feedback below. Processed feedback is archived under `iterations/`.

## New feedback
```

Intake checklist:

1. Read current inbox text and any chat feedback for this cycle.
2. Copy pending text **verbatim** to `<record-dir>/iterations/NNN-YYYY-MM-DD-<slug>/feedback.md` (record channel and time; for chat use verbatim or a clearly marked paraphrase + channel/time).
3. Re-read the inbox immediately before clearing; if new lines appeared, append them too.
4. Reset `<record-dir>/FEEDBACK_INBOX.md` to the header + pointer to the latest archive + empty `## New feedback`.

Never delete unarchived text; pending text is not a decision.

## Iteration packets

Each feedback-to-review cycle is one iteration in `<record-dir>/iterations/NNN-YYYY-MM-DD-<slug>/`:

- `feedback.md` — verbatim consumed feedback (or note "none — autonomous continuation").
- `REPORT.md` — frozen report whose literal first line is:
  `> HISTORICAL — NOT CURRENT. Current direction is in RESEARCH_BRIEF.md and PLAN.md.`

Report fields:

```markdown
# Iteration NNN — YYYY-MM-DD — <slug>

## Feedback consumed
## Goal snapshot
## Work done
## Findings / evidence links
## Decisions / assumptions
## Exploration changes
## Open decisions
## Next step
## Per-item disposition
1. <feedback item> — **<applied|decision|assumption|queued|declined with reason|acknowledged>**: <short result>
```

Record a per-item disposition for every consumed feedback item; keep routine detail brief and linked. An autonomous continuation gets the next numbered packet labelled "no new user feedback" and lists its assumptions. Frozen packets are never rewritten.
