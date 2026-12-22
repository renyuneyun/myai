# Agent guide

- **Do not switch this checkout's branch or otherwise disturb this directory**; other processes are using it.
- **Make changes in a worktree under `.worktrees/`** (for example `.worktrees/<name>`). Commit there, then attempt to rebase this directory's current branch onto the new commit(s).
- **Task record (`task-record` skill):** resolve the task's record root first — the main checkout of the git repo that owns the task; a nested-repo task uses that repo's `.task/`, not the shared workspace root, and only a multi-repo or out-of-repo task uses the workspace root. Then, when `.task/` exists at that root, read the record matching your task first — `.task/PROGRESS.md`, or `.task/<slug>/PROGRESS.md` when the task has its own record — for the overall plan, completed steps, and state; the record's `PLAN.md` has goal, scope, and decisions, its `NOTES.md` reusable findings, and `git log -p -- .task/` is history. Rules: [skills/task-record/SKILL.md](skills/task-record/SKILL.md).
