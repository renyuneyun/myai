# Explorations and worktrees

Use when the program has multiple/parallel or abandoned explorations. Keep the program's canonical record in the owning repository's main checkout; linked worktrees never own `.task/`, `RESEARCH_BRIEF.md`, `FEEDBACK_INBOX.md`, or iterations, and the user uses only the canonical record.

## Register

Create `<record-dir>/EXPLORATIONS.md` when multiple/parallel or abandoned explorations exist. One row per exploration: id, question/hypothesis, status, owner/worker, workspace (worktree path + branch + base commit, or artifact dir), latest evidence/decision pointer, last update.

Statuses:

- `active` — being worked now
- `parallel` — intentionally kept running alongside another line
- `paused` — deferred by choice or user absence
- `blocked` — waiting on external input/dependency
- `concluded` — enough evidence/decision reached (success or negative)
- `abandoned` — stopped without conclusion (dead end, superseded, user-directed)

## Workspaces and ownership

- Code explorations use separate linked worktrees/branches registered with path, branch, base commit, owner, status.
- Pure research artifacts live under `<record-dir>/explorations/<id>/` (or a reserved worker output directory).
- Follow `task-record`'s single-writer owner/worker protocol: owner alone edits shared docs; a dispatched worker gets a fresh id and append-only journal at `<record-dir>/workers/<agent-id>.md`, reads living docs read-only, writes only its journal + assigned worktree/output, and reports evidence/blockers. The owner never writes a worker journal; if the owner does the work itself, do not fabricate one — use register/artifacts/log. Owner integrates code before docs.
- Independent programs keep their own `.task/<slug>/` and never edit this program's files; keep the repo `AGENTS.md` pointer generic per task-record.

## Outcomes and cleanup

- `concluded` → promote result to brief/plan/NOTES, mark row concluded with evidence/commits.
- `active`/`parallel` → keep visible.
- `paused`/`blocked` → record what is awaited.
- `abandoned` → record reason, time, evidence/branch/artifact pointers.
- Before removing a worktree, record its branch, base, and latest commit in the register and preserve a recoverable branch/commit pointer.
- Never silently delete an unrecorded exploration.
