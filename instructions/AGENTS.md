# Global agent instructions (reference)

This file is a canonical, copy-pasteable set of global instructions. It is
**not** deployed by `deploy.sh` and is never linked into an agent's config
directory: global instruction files belong to their owner, who may keep other
rules in them. Copy the sections you want into a project's `AGENTS.md` /
`CLAUDE.md`, or into your own global instruction file, and edit them there.

## Worktrees

- Create new worktrees under `.worktrees/` at the project root.
- Before creating one, verify the directory is ignored:
  `git check-ignore -q .worktrees`; if it is not, add `.worktrees/` to the
  project's `.gitignore` first.
- Prefer the harness's native worktree tool. Fall back to
  `git worktree add .worktrees/<name> -b <branch>` only when no native tool
  exists.
- Do not create worktrees outside the project directory.

## Task records

- For any task with more than one step, load the `task-record` skill **before**
  the first change, and keep the task's `PLAN.md` and `PROGRESS.md` current
  under the task's record root (`.task/` or `.task/<slug>/` for a task with its
  own record), including the overall plan and completed steps in `PROGRESS.md`.
- The record root is the main checkout of the single git repo inside the
  workspace that owns the task, so a nested repo uses that repo's `.task/`
  rather than the shared workspace root. Use the workspace root only when the
  task spans repositories or has no owning repository inside the workspace
  (including when only an enclosing repo above the workspace exists). In a
  linked worktree, the canonical record stays in the repo's main checkout.
- This is the only reliable trigger: the skill list alone is scanned too
  selectively for bookkeeping skills to be picked up automatically.
- Prefer tracking `.task/` in git and commit it at meaningful checkpoints so
  old versions live in git history. Do not add `.task/` to `.gitignore` unless
  repository policy or sensitive content requires it.
- While a record exists, merge a very short pointer into the record root's
  `AGENTS.md` (or equivalent): name the skill, point to the matching record
  (`.task/PROGRESS.md`, or `.task/<slug>/PROGRESS.md` when the task has its
  own record) first, and name the other core files. Do not copy status or the
  plan there.
- For parallel agents, follow the skill's owner/worker rules: one owner writes
  the shared record; workers own their journals; archiving and takeover follow
  the same skill.

## Artifacts

- Work product — data you downloaded, a tool you patched, a report you
  generated — belongs in the workspace, in the directory its producer uses
  (`.gh-issues/`, `.envs/bin/`) or one named for it. That is what survives the
  session and what the user comes back to.
- Scratch you will delete before you reply — a one-shot probe, a throwaway
  copy — can go in the harness's temp directory.
- Name the artifact path in your final message.
