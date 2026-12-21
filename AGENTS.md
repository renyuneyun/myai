# Agent guide

- **Do not switch this checkout's branch or otherwise disturb this directory**; other processes are using it.
- **Make changes in a worktree under `.worktrees/`** (for example `.worktrees/<name>`). Commit there, then attempt to rebase this directory's current branch onto the new commit(s).
- **Task record (`task-record` skill):** when `.task/` exists, read `.task/PROGRESS.md` first for the overall plan, completed steps, and state; `.task/PLAN.md` has goal, scope, and decisions, `.task/NOTES.md` reusable findings, and `git log -p -- .task/` is history. Rules: [skills/task-record/SKILL.md](skills/task-record/SKILL.md).
