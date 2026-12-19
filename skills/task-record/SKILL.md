---
name: task-record
description: Use before starting a multi-step task, and when resuming or taking over unfinished work or an existing plan/progress file — especially when the task could be interrupted (tight budget, many files, long-running commands, compaction) or the user asks to track or hand off progress.
---

# Task record

## Overview

**Core principle:** the transcript dies; the record doesn't. Keep a small record in the workspace so the human can see where the task stands, and a cold agent can take over without re-deriving your intent.

## When to Use

**Test:** will losing the current context cost real work to reconstruct? If yes — a multi-step plan, work spanning sessions, several files or sources, delegated work, or a user who asked to track it — create `.task/PLAN.md` and `.task/PROGRESS.md` **before your first edit or command that changes anything**.

Do it even when you expect to finish in this session. The record costs ten lines; the case it covers is the one where you are cut off mid-step.

Already deep in such a task with no record? Start one now, from the current state, and mark the first entry `backfilled`.

Already has a plan or progress file outside `.task/`? Move it in before you read it further — see Layout.

Not for: single-step edits and lookups that finish in one turn.

## Layout

```
.task/
├── PLAN.md
├── PROGRESS.md
└── archive/          # only when condensing
```

At the workspace root. In a git repo, add `.task/` to `.gitignore` unless the record itself is the deliverable. A second concurrent task in one workspace gets `.task/<slug>/`. Other skills may keep their own subdirectories here — research keeps its sources under `.task/sources/`.

**A record already exists elsewhere.** A root `PLAN.md`/`PROGRESS.md`, or an earlier agent's notes, that describe *this task* is the record — do not continue in place. `mkdir -p .task && mv PLAN.md PROGRESS.md .task/` is your first action, before you read them further; if either was tracked, `git rm --cached` it, then log the move. (`git mv` refuses when the destination is gitignored.) Files that are project documentation — a roadmap, a design doc, the README — are not task state and stay where they are.

**Other ledgers.** A plan-execution checklist, a research log, or a TODO file is not a substitute for the state block and the resume path. Keep `.task/` as the one place that says where the task stands, and point at the other files instead of copying them.

## PLAN.md — intent

Goal (what done looks like), success criteria, ordered steps, out of scope, constraints, and a dated **Decisions** list: what was decided, why, and what was rejected.

Rewrite it when the truth changes. A new instruction reshapes goal, steps, and scope in place — never add an "Update" line or an "Amendments" section. When a restructuring is material, the superseded version goes to `archive/PLAN-YYYY-MM-DD.md`, and the decision entry says what changed and why.

## PROGRESS.md — state and history

A state block at the top, rewritten in place, then the log:

```markdown
## State — 2026-12-19T22:56+0800

- Workspace: /path/to/repo (branch, short HEAD)
- Position: step 3 of 6 — <what this step is>
- Next action: <one executable action: the file or command, and the expected result>
- Blockers: none | what is needed, and from whom
- In flight: files being changed or commands being run right now
- Verified: <command> passed @ <time>
```

Below it, one entry per substantive step:

```markdown
### 2026-12-19T22:56+0800 — <what changed>

- did X; `command` → result
- surprise: Y behaves differently from what the plan assumed
```

**Timestamps:** run `date +%Y-%m-%dT%H:%M%z` in a shell call you are already making and paste the output. Format is `YYYY-MM-DDTHH:MM±HHMM` — date, time, and offset. Never estimate, round, or invent a time: `00:00`, a bare date, or yesterday's clock are fabrications, not shortcuts — they make stale state look fresh. If you genuinely cannot run a command this turn, write `time unknown` and never a guess.

Log outcomes, not intentions.

**Write-ahead:** before a substantive step, set `Next action` to the step you are about to take; after it, append the log entry and advance the block. The step in flight is then always what a recovery sees, so a kill mid-step leaves an accurate pointer instead of a false "done". Forced updates: anything that changes the workspace, anything risky or irreversible, anything long-running, and every context boundary. Batch trivial steps.

**Interruption:** on any stop, cancel, or context boundary, update the state block first, then stop.

## Resuming (cold start)

1. Read `PLAN.md`, then the state block. Read the log only as needed.
2. Check identity: directory, branch, and HEAD should match. If they do not, find the right checkout before touching anything.
3. Verify cheaply: `git status`/`diff`, existence of the files the block names, and rerun the recorded verification if it is quick. A clean tree is not evidence: broken work gets committed too.
4. Reconcile: reality wins over the record. Append a `reconciled:` entry naming the discrepancy, fix the block, and never delete an entry because it turned out to be wrong.
5. Act on `Next action`. If it is now wrong, fix the block and log why before doing something else.
6. Do not redo work the log marks done. Do not reverse a recorded decision without a new decision entry saying why.

## Keep it short, keep it complete

Active files must be readable in one pass. When `PROGRESS.md` passes roughly 150 lines or a phase closes, move finished entries to `archive/PROGRESS-YYYY-MM-DD.md` and leave a one-line pointer. The archive is never edited or deleted — it is what makes a full rerun or later inspection possible.

Concise means no repetition and no restating the code. It does not mean dropping the identity of a file, the reason for a decision, or the command that proved the step.

## Finishing

Set `Position: complete`, put the evidence (tests, paths, links) in the block, and keep the record. Delete nothing.

## Rationalizations

| Excuse | Reality |
|---|---|
| "It's a short task, I'll finish it" | You cannot see the interruption coming. Ten lines now beats a lost hour. |
| "I only have a few calls left; I'll record at the end" | Budget pressure is when the record matters most. |
| "The code and git log show what I did" | They show what changed — not why, what was rejected, or what is half-done. |
| "I'll write it once I have real progress" | A kill mid-step then leaves no pointer. Write ahead, not behind. |
| "There's already a PROGRESS.md here" | Keep one source of truth: move it into `.task/` before reading it further. |
| "The user said keep it short" | Shortening means moving old entries to `archive/`, not deleting them. |
| "The README documents this" | Docs describe the product, not the task's state and next action. |
| "Timestamps are cosmetic; the structure is what matters" | The time is how a reader knows the block is current and which entry came first. |
| "Running `date` costs a call I can't spare" | Put it in a shell call you are already making. Zero extra calls. |
| "Any plausible time satisfies the format" | A fabricated time is worse than none: it makes stale state look fresh. |

## Red Flags — stop and fix

- "I'll write it up at the end." / "The code speaks for itself." — the end may never come, and the next agent lacks your context.
- `Next action` names a topic ("continue implementation") instead of one executable action.
- Any bare date, or a `Verified` line with no time.
- A time that did not come from `date` — `00:00`, a rounded hour, yesterday's date.
- A state timestamp older than the newest log entry — the block is stale.
- Appending `## Update` or an "Updated …" line instead of restructuring, or deleting old entries instead of archiving them.
- Two progress files: a root `PROGRESS.md` kept alongside `.task/`, or a root `PROGRESS.md` still being edited.
- Condensing by deleting log lines while the user asked to "keep it short".
- A takeover that edits before checking identity and verification.