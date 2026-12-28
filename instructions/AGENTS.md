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

- Load the `task-record` skill when a task needs a durable record: the user
  asks to track or hand off progress; you are resuming or taking over an
  existing `.task/` record; work is split across agents or worktrees; the task
  is long-running or cross-session and could be interrupted or compacted before
  git/tests/project docs preserve its intent and state; or another active skill
  requires it. Routine single-session software changes — even multi-file ones —
  do not need a record unless the user asks. When it applies, load the skill
  **before the first change** and keep the task's `PLAN.md` and `PROGRESS.md`
  current under the task's record root (`.task/` or `.task/<slug>/` for a task
  with its own record), including the overall plan and completed steps in
  `PROGRESS.md`.
- The record root is the main checkout of the single git repo inside the
  workspace that owns the task, so a nested repo uses that repo's `.task/`
  rather than the shared workspace root. Use the workspace root only when the
  task spans repositories or has no owning repository inside the workspace
  (including when only an enclosing repo above the workspace exists). In a
  linked worktree, the canonical record stays in the repo's main checkout.
- These explicit conditions are the reliable trigger for loading it: the skill
  list alone is scanned too selectively for bookkeeping skills to be picked up
  automatically.
- Keep new records out of an existing git repo's history by default: add
  `.task/` to `.gitignore` if it is not already ignored (do not hide it in
  `.git/info/exclude`) and leave the record uncommitted. Default to tracking
  new records too when the repo already tracks task records (`git ls-files
  .task` is non-empty), or when the user/project asks or the record is the
  deliverable; then commit the record at meaningful checkpoints. In a
  workspace with no git repo that this task will not turn into a repo, use a
  git repo inside `.task/` for record history.
- While a tracked record exists (or in a no-git workspace), merge a very short
  pointer into the record root's `AGENTS.md` (or equivalent): name the skill,
  point to the matching record (`.task/PROGRESS.md`, or
  `.task/<slug>/PROGRESS.md` when the task has its own record) first, and name
  the other core files. Do not copy status or the plan there. For a
  local/untracked record inside an existing git repo (including linked-worktree
  tasks), do not add `.task` to `AGENTS.md`; resume discovery checks `.task/`
  at the record root directly.
- Every active file in `.task/` starts with a visible record stamp: update
  time, tracking mode, root/task paths, branch, and full commit ID(s). Update
  it on each rewrite (worker journals stamp once and add head/time per
  appended entry). For linked-worktree tasks keep the local record in the main
  checkout's `.task/`, never in the worktree or its commits. After rebase,
  amend, reset, cherry-pick, squash, or branch rename, update stamps/State and
  log old→new commit IDs in a `reconciled:` entry; keep old entries.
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
