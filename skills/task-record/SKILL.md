---
name: task-record
description: Use before starting a multi-step task, and when resuming or taking over unfinished work or an existing plan/progress file — especially when the task could be interrupted (tight budget, many files, long-running commands, compaction) or the user asks to track or hand off progress.
---

# Task record

## Overview

**Core principle:** the transcript dies; the record doesn't. Keep a small live record in the workspace so the human can see the whole plan, what is done, and where the task stands, and a cold agent can take over without re-deriving your intent. Keep the current record readable and let git hold superseded versions when it can.

## When to Use

**Test:** will losing the current context cost real work to reconstruct? If yes — a multi-step plan, work spanning sessions, several files or sources, delegated work, or a user who asked to track it — create `.task/PLAN.md` and `.task/PROGRESS.md` **before your first edit or command that changes anything**, and add the `AGENTS.md` pointer described below.

Do it even when you expect to finish in this session. The record costs ten lines; the case it covers is the one where you are cut off mid-step.

Already deep in such a task with no record? Start one now, from the current state, and mark the first entry `backfilled`.

Already has a plan or progress file outside `.task/`? Move it in before you read it further — see Layout.

Not for: single-step edits and lookups that finish in one turn.

## Layout

```
.task/
├── PLAN.md
├── PROGRESS.md
├── NOTES.md                         # reusable know-how
├── scripts/                         # task-specific helpers, if any
└── archive/<YYYY-MM-DDTHHMM+0800>/  # only when git history is unavailable
```

At the workspace root. In a git repo, **prefer tracking `.task/` in git**; do not add it to `.gitignore` by default. If an existing rule already ignores `.task/`, remove that rule unless repository policy or sensitive content requires it. Commit the record when it is created and at meaningful checkpoints (for example after a completed step or a decision) so older versions stay recoverable with `git log -p -- .task/`. If the record must stay untracked, respect that and use local snapshots when needed. A second concurrent task in one workspace gets `.task/<slug>/`. Other skills may keep their own subdirectories here — research keeps its sources under `.task/sources/`.

**Point to the record from `AGENTS.md`.** Read the workspace root's `AGENTS.md` (create it if absent) and merge in a very short block, preserving its existing content. About two lines is enough: name the skill and say what to read first; do not copy rules, the plan, or status into it. For example:

```markdown
Task record (`task-record` skill): read `.task/PROGRESS.md` first for the overall plan, completed steps, and current state. Goal, scope, and decisions: `.task/PLAN.md`; reusable findings: `.task/NOTES.md`. History: `git log -p -- .task/`.
```

If the project keeps its instructions in another conventional file, add the pointer there instead. Update the pointer when the record moves; keep it focused on the entry and core files.

**A record already exists elsewhere.** A root `PLAN.md`/`PROGRESS.md`, or an earlier agent's notes, that describe *this task* is the record — do not continue in place. Move it into `.task/` before reading further (if the destination is ignored, remove the old tracked paths from the index too), then log the move. Files that are project documentation — a roadmap, a design doc, the README — are not task state and stay where they are.

**Other ledgers.** A plan-execution checklist, a research log, or a TODO file is not a substitute for the progress view and the resume path. Keep `.task/` as the one place that says what the plan is, what is done, and where the task stands, and point at the other files instead of copying them.

## PLAN.md — intent and decisions

Goal (what done looks like), success criteria, out of scope, constraints, and a **Decisions** list: each item timestamped, with what was decided, why, and what was rejected. Keep the ordered execution steps in `PROGRESS.md` so there is one checklist, not a second copy here.

Rewrite `PLAN.md` when the truth changes. A new instruction reshapes goal, scope, and decisions in place — never add an "Update" line or an "Amendments" section. Superseded versions live in git (or the fallback archive); the Decision entry says what changed and why.

## PROGRESS.md — plan, state, and log

A state block at the top, rewritten in place; then the **whole plan as a checklist**; then the log. The checklist is the single source of truth for the ordered steps: keep every step visible, mark finished ones `[x]`, and never hide the overall plan while showing only the current step.

```markdown
## State — 2026-12-19T22:56+0800

- Workspace: /path/to/repo (branch, short HEAD)
- Position: step 3 of 6 — <what this step is>
- Next action: <one executable action: the file or command, and the expected result>
- Blockers: none | what is needed, and from whom
- In flight: files being changed or commands being run right now
- Reuse: `.task/NOTES.md` — <N items>, last checked <time>
- Verified: <command> → <result> @ <time>
- History: `git log -p -- .task/` | `.task/archive/<timestamp>/`

## Plan

- [x] 1. <completed step>
- [x] 2. <completed step>
- [ ] 3. <current step>
- [ ] 4. <remaining step>
```

Below the checklist, one entry per substantive step:

```markdown
### 2026-12-19T22:56+0800 — <what changed>

- did X; `command` → result
- surprise: Y behaves differently from what the plan assumed
```

**Timestamps:** run `date +%Y-%m-%dT%H:%M%z` in a shell call you are already making and paste the output. Format is `YYYY-MM-DDTHH:MM±HHMM` — date, time, and offset. Never estimate, round, or invent a time: `00:00`, a bare date, or yesterday's clock are fabrications, not shortcuts — they make stale state look fresh. If you genuinely cannot run a command this turn, write `time unknown` and never a guess.

Log outcomes, not intentions.

**Write-ahead:** before a substantive step, set `Next action` to the step you are about to take; after it, append the log entry, tick or update the checklist, and advance the block. The step in flight is then always what a recovery sees, so a kill mid-step leaves an accurate pointer instead of a false "done". Forced updates: anything that changes the workspace, anything risky or irreversible, anything long-running, and every context boundary. Batch trivial steps.

**Interruption:** on any stop, cancel, or context boundary, update the state block and checklist first, then stop.

## NOTES.md — reusable know-how

Three short sections; record anything a successor would otherwise pay to rediscover:

- **Assets** — a script or command that works: path, invocation, what it produces, when verified.
- **Access** — where things are and how to reach them: file locations, URL patterns, auth or token locations, encodings, pagination, rate limits.
- **Traps** — what misleads and why: a page that looks current but is stale, a decoy file, an endpoint that returns success with empty data.

**Every item carries a time and a trust mark:**

```markdown
### 2026-12-19T23:10+0800 verified — fetch the vendor spec
`curl -L <url> -o .task/sources/spec/original.html` → 200, 44 KB.

### 2026-12-19T23:10+0800 unverified — the docs claim page 2 starts at offset 100
```

`unverified` is a hypothesis, not a fact. A lesson with no time and no trust mark is unverifiable and will mislead.

**Notes drift.** Before relying on an item, re-test it cheaply — run the command, fetch the URL, open the file. If it no longer holds, add a dated `superseded` line saying what changed and the current truth. Do not silently delete or quietly use a stale item. Prune it only under the archiving rule below.

Keep task-specific scripts in `.task/scripts/` and point at them here; do not paste code into the record. Installed tools still go in `.envs/` (see `env-isolation`).

## History and archiving

- **Use git first.** With the record tracked, git is the archive: commit at meaningful checkpoints, and commit the current version before pruning anything so the material about to leave the active file is reachable; read old versions with `git log -p -- .task/<file>`. Do not duplicate those versions under `.task/archive/`.
- **Keep current truth live.** Plans, completed steps, decisions that explain the present, and current notes stay in the active files. When a specific earlier version still helps explain the current state, leave a durable pointer to it (commit and path, or snapshot path) in the `History` line or the relevant Decision — do not assume a reader will dig through git log.
- **Archive only obsolete bulk.** Condense a record only when it is both too long to read in one pass **and** some of its content no longer applies to current work. Never archive merely because a phase closed or a line threshold was crossed. Keep the overall plan and completed status in `PROGRESS.md`; move out only stale log detail or superseded material. Apply the same rule to `PLAN.md` and `NOTES.md`.
- **Fallback without git history.** If the record is untracked or git is unavailable, before removing obsolete material snapshot the affected active files into `.task/archive/<YYYY-MM-DDTHHMM+0800>/` and leave a pointer to it. Snapshots are never edited or deleted. Then rewrite the active files to current truth. Directory names use `date +%Y-%m-%dT%H%M%z` (no colon, filesystem-safe); timestamps inside files keep the `HH:MM` form.

Concise means no repetition and no restating the code. It does not mean dropping the identity of a file, the reason for a decision, the whole plan/completion view, or the command that proved the step.

## Resuming (cold start)

1. Read the workspace `AGENTS.md` pointer, then `PROGRESS.md`: state block and overall checklist first, log only as needed. Read `PLAN.md` for goal, scope, and decisions.
2. Read `NOTES.md`: trust `verified` items provisionally, treat `unverified` ones as hypotheses, and re-test anything you are about to depend on.
3. Check identity: directory, branch, and HEAD should match. If they do not, find the right checkout before touching anything.
4. Verify cheaply: `git status`/`diff`, existence of the files the block names, and rerun the recorded verification if it is quick. A clean tree is not evidence: broken work gets committed too.
5. Reconcile: reality wins over the record. Append a `reconciled:` entry naming the discrepancy, fix the block, and never delete an entry because it turned out to be wrong.
6. Act on `Next action`. If it is now wrong, fix the block and log why before doing something else.
7. Do not redo work the checklist and log mark done. Do not reverse a recorded decision without a new decision entry saying why.

## Finishing

Set `Position: complete`, tick the completed steps in the overall checklist, put the evidence (tests, paths, links) in the block, and keep the record. Delete nothing. Leave the `AGENTS.md` pointer in place: it describes the record's entry and core files, not transient status.

## Rationalizations

| Excuse | Reality |
|---|---|
| "It's a short task, I'll finish it" | You cannot see the interruption coming. Ten lines now beats a lost hour. |
| "I only have a few calls left; I'll record at the end" | Budget pressure is when the record matters most. |
| "The code and git log show what I did" | They show what changed — not why, what was rejected, or what is half-done. Keep the intent and live state in the record; git preserves old versions. |
| "I'll write it once I have real progress" | A kill mid-step then leaves no pointer. Write ahead, not behind. |
| "There's already a PROGRESS.md here" | Keep one source of truth: move it into `.task/` before reading it further. |
| "I'll keep `.task/` ignored out of habit" | In a git repo, track it unless repo policy or sensitive content forbids it. Git is cheaper and more complete than duplicate snapshots. |
| "The plan is already in `PLAN.md`" | `PROGRESS.md` must show the whole plan and which items are complete at a glance. |
| "I'll snapshot at every phase close / line threshold" | Archive only when the record is both too long and no longer relevant. A phase close alone changes nothing. |
| "Git log is enough to understand the present" | Old versions are history; keep the live plan, decisions, and pointers where a reader will see them. |
| "AGENTS.md is project docs, so leave it alone" | Merge a two-line pointer to the task record without disturbing existing rules; no status or plan copy. |
| "The user said keep it short" | Shorten only by removing repetition and obsolete material, with history preserved by git or a fallback snapshot. |
| "The README documents this" | Docs describe the product, not the task's state and next action. |
| "Timestamps are cosmetic; the structure is what matters" | The time is how a reader knows the block is current and which entry came first. |
| "Running `date` costs a call I can't spare" | Put it in a shell call you are already making. Zero extra calls. |
| "Any plausible time satisfies the format" | A fabricated time is worse than none: it makes stale state look fresh. |
| "The notes say it works" | Notes drift. Check the item's time, re-test it, record the new result. |
| "I'll paste the working script into the record" | Point at `.task/scripts/<file>`; pasted code goes stale and bloats the record. |

## Red Flags — stop and fix

- "I'll write it up at the end." / "The code speaks for itself." — the end may never come, and the next agent lacks your context.
- `PROGRESS.md` has no overall plan checklist, or completed items disappear from it.
- `AGENTS.md` is ignored, overwritten, or filled with the plan/status instead of a short pointer.
- `.task/` is blanket-ignored in a git repo without a project or sensitivity reason.
- `.task/archive/` duplicates history that git already tracks.
- Archiving triggered by a closed phase or line count alone, without obsolete content.
- Current, still-relevant plan, decision, or note content is dropped just to shorten the file.
- An old version that explains the current state is left undiscoverable with no pointer.
- `Next action` names a topic ("continue implementation") instead of one executable action.
- Any bare date, or a `Verified` line with no time; a time that did not come from `date`.
- A state timestamp older than the newest log entry — the block is stale.
- Appending `## Update` or an "Updated …" line instead of restructuring.
- Two progress files: a root `PROGRESS.md` kept alongside `.task/`, or a root `PROGRESS.md` still being edited.
- A `NOTES.md` item with no time or no trust mark, or an `unverified` item used as fact.
- Deleting a superseded note silently instead of dating the correction or archiving it under the rule.
- An untracked record is condensed without a snapshot/durable history pointer.
- A takeover that edits before checking identity and verification.
