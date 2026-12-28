# File formats and templates

All paths below are under `<record-dir>` (`.task/` or `.task/<slug>/`, from `task-record`), never the workspace root. Use these skeletons when creating or updating the living and frozen files. `PLAN.md`, `PROGRESS.md`, `NOTES.md`, and source indexing follow `task-record` and `research-rules`.

## `<record-dir>/USER_GUIDANCE.md`

See `user-guidance.md` for ownership/update rules and the template.

## `<record-dir>/RESEARCH_BRIEF.md`

One-page current brief and the **single durable user-facing review surface** — the user always knows to check this file for current truth and anything needing them. Update every iteration; on conflict, `PLAN.md`/`PROGRESS.md` win and the brief is corrected. Keep these fixed top sections in order:

```markdown
# Research brief — <program>
Updated: <timestamp>
Status: <No reply needed — continuing with X. | No reply needed — stopped at checkpoint: <reason>; next: X. | Needs your attention — <one-line waiting decision/blocker>. | Goal met — no reply needed.>

## Needs your attention
- **<YYYY-MM-DDTHH:MM±HHMM> — <short title>** — Status: Waiting for you | Proceeding on safe default (reply to veto)
  - Context: <1–2 sentences; concrete example if useful; define shorthand>
  - Question / decision: <direct question or what the user decides>
  - Options: <...>
  - Recommendation: <...>
  - Safe default: <...> (or: none — waiting)
  - Details recorded: `<path>#<section>`   # when detail already exists; otherwise inline above

(or: **None — nothing blocking.**)

## FYI / proceeding on assumptions
- **<YYYY-MM-DDTHH:MM±HHMM> — <item>** — Status: <finding | proceeding on assumption>; action: <what the agent is doing>; reverse: <how/when to change>; details: `<path>#<section>`

(or: None.)

## Agreed goal
## Working assumptions
## Current synthesis / findings
## Next step / resume action
## Pointers
- User guidance: USER_GUIDANCE.md
- Feedback inbox: FEEDBACK_INBOX.md
```

Rules:

- `Needs your attention` holds only real decisions, blockers, or open questions requiring user input/awareness. Never put routine findings, plain FYI, or "no blocking decisions" there. `Waiting for you` means blocked with no safe default; `Proceeding on safe default (reply to veto)` is a disclosed reversible default for a real decision.
- Every attention item is self-contained and timestamped: context, direct question, options, recommendation, safe default, status, and exact details pointer when detail already exists.
- `FYI / proceeding on assumptions` holds non-blocking findings and reversible working assumptions the agent is acting on; each item is timestamped and states the action and reverse/change condition. Working-assumption detail also stays in `## Working assumptions` without full duplication.
- When context/evidence is already recorded elsewhere, mark it explicitly with exact file path + section/anchor inside the item; a generic "see brief" or link label is not enough. Keep enough inline context that the item is understandable without opening the file.
- Keep brief and chat status wording aligned with `PROGRESS.md` State. Remove resolved attention items from the brief front page; disposition them in the report/`PLAN.md`.

## Review message to the user

The brief is canonical; chat is the notification/pointer layer and must mirror the same status line and each attention item self-contained (not just a link). Use the same structure in chat replies and `RESEARCH_BRIEF.md`:

```markdown
<one top status line: `No reply needed — continuing with <X>.` | `No reply needed — stopped at checkpoint: <legitimate reason>; next action: <X>.` | `Needs your attention — <waiting decision/blocker>.` | `Goal met — no reply needed.`>

**Needs your attention**
- **<YYYY-MM-DDTHH:MM±HHMM> — <title>** — Status: Waiting for you | Proceeding on safe default (reply to veto)
  Context: ...; Decision: ...; Options: ...; Recommendation: ...; Safe default: ...; Details recorded: `<path>#<section>`.

(or **Needs your attention:** None — nothing blocking.)

**FYI / proceeding on assumptions**
- **<YYYY-MM-DDTHH:MM±HHMM> — <item>** — <action / reverse / pointer>

**Direction**
**Delta / evidence**
**Next step / resume action**
**Pointers**
```

- Every attention item appears in both brief and chat with the same timestamp, status, concrete context (define shorthand; concrete example if helpful; optional small figure only when it clarifies), direct question, options, recommendation, safe default, and explicit details pointer.
- Do not ask for approval of routine work; findings/assumptions without a user decision go under `FYI / proceeding on assumptions`. The top status line must match the stop/continue rule (`autonomy.md`): never imply a decision is needed when continuing or when stopping at a checkpoint due to a limit/cadence.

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
