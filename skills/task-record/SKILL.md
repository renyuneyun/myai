---
name: task-record
description: Use when the user asks to track or hand off progress, when resuming or taking over an existing task record/plan/progress file, when work is split across agents or worktrees, or for long-running/cross-session work that could be interrupted or compacted (tight budget, long commands, many sources) and whose intent/state git or tests do not preserve. Routine single-session software changes do not need it unless asked.
---

# Task record

## Overview

**Core principle:** the transcript dies; the record doesn't. Keep a small live record in the workspace so the human can see the whole plan, what is done, and where the task stands, and a cold agent can take over without re-deriving your intent. Keep the current record readable and preserve superseded versions with git or local snapshots as appropriate. One record has one writer: its owner; parallel workers contribute through their own journals.

## When to Use

**Test:** will losing the current context lose work or intent that the repo, git history, tests, or project docs do not preserve? If yes — work spanning sessions or at risk of interruption/compaction, delegated or parallel work (including agents in other worktrees), research or source-gathering with decisions to retain, a user who asked to track or hand off progress, or another active skill requiring it — the owner creates `PLAN.md` and `PROGRESS.md` in the record directory under the task's record root (`.task/` or `.task/<slug>/`) **before the first edit or command that changes anything**, and follows the pointer rule described below.

When the test above passes, do it even when you expect to finish in this session. The record costs ten lines; the case it covers is the one where you are cut off mid-step.

For parallel work, set up the record and worker assignments before dispatching (see Concurrent and parallel work below). If you were dispatched as a worker, do not create a record: use the record and journal paths in your assignment; the shared record is read-only to you.

Already deep in such a task with no record? Start one now, from the current state, and mark the first entry `backfilled`.

Already has a plan or progress file outside `.task/`, or an older-format record from an earlier version of this skill? Find it and migrate it into the task's record directory under the task's record root (`.task/` or `.task/<slug>/`) before you read it further — see Layout.

Not for: single-step edits and lookups that finish in one turn, or routine single-session software changes — even multi-file edits or many tool calls — where commits, tests, and code comments already preserve the result. Use it anyway when the user explicitly asks for a record or invokes this skill.

## Layout

```
.task/
├── PLAN.md
├── PROGRESS.md
├── NOTES.md                         # reusable know-how
├── sources/                         # research sources (see research-rules)
├── workers/<agent-id>.md            # append-only journals (parallel work)
├── scripts/                         # task-specific helpers, if any
├── <slug>/                          # another concurrent task's record (same layout)
└── archive/<YYYY-MM-DDTHHMM+0800>/  # only when git history is unavailable
```

Paths inside a record (`PLAN.md`, `PROGRESS.md`, `NOTES.md`, `sources/`, `workers/`, `scripts/`, `archive/`) are relative to its directory. In commands below, `<record-dir>` means `.task/` or `.task/<slug>/` relative to the record root.

At the **record root** (see below). Keep new records out of an existing git repo's history unless the repo already tracks task records (`git ls-files .task` is non-empty), the user/project asks to track them, or the record itself is the deliverable. By default make sure `.task/` is in the repo's `.gitignore` (add it if missing; do not hide it in `.git/info/exclude`), leave the record uncommitted, and preserve superseded versions with local snapshots (see History and archiving). When tracking is already established or requested, remove any ignore rule that blocks adding the record, then track and commit it when created and at meaningful checkpoints (for example after a completed step or a decision) so older versions stay recoverable with `git log -p -- <record-dir>/` run from the record root. When the task runs in a workspace with no git repo and will not create one, it is fine to initialize git inside `.task/` for record history (`git -C .task log -p`); do not turn the workspace root into a repo for it. For a linked-worktree task the canonical local record still lives in the main checkout's `.task/`; never copy it into the worktree or commit it from the worktree branch. A second concurrent task in the same record root gets `.task/<slug>/`; two agents working on the same task share its single record and use the owner/worker protocol below. Other skills may keep their own subdirectories here — research keeps its sources under the record's `sources/`.

**Point to tracked records from `AGENTS.md`.** If the record is tracked in the project git repo, or lives in a workspace with no git repo (where `AGENTS.md` is local too), read the **record root's** `AGENTS.md` (create it if absent) and merge in a very short block, preserving its existing content. About two lines is enough: name the skill and say what to read first; do not copy rules, the plan, or status into it. For a local/untracked record inside an existing git repo — including every linked-worktree task — do **not** add or update `AGENTS.md`: it is tracked per branch while `.task/` is not, so the pointer misaligns branches and advertises files git does not carry. Resume discovery checks `.task/` directly (see Resuming). For example (tracked record):

```markdown
Task record (`task-record` skill): if a matching record exists, read it first — `.task/PROGRESS.md`, or `.task/<slug>/PROGRESS.md` when the task has its own record — for the overall plan, completed steps, and current state. Goal, scope, and decisions: the record's `PLAN.md`; reusable findings: its `NOTES.md`. History: `git log -p -- .task/` when tracked, or local `archive/` snapshots.
```

If the project keeps its instructions in another conventional file, add the pointer there instead. Update the pointer when the record moves; keep it focused on the entry and core files. When several records coexist, keep the pointer generic (covering `.task/PROGRESS.md` and `.task/<slug>/PROGRESS.md`) and do not add per-task pointer blocks. For a record rooted in a nested repository this file is the nested repository's own `AGENTS.md`, not the shared parent's; a workspace-level instruction file loaded for every task may carry one generic nested-repo line, without per-task records.

**A record already exists elsewhere.** A root `PLAN.md`/`PROGRESS.md`, or an earlier agent's notes, that describe *this task* is the record — do not continue in place. Move it into the task's record directory under its record root before reading further (if the destination is ignored, remove the old tracked paths from the index too), then log the move. Files that are project documentation — a roadmap, a design doc, the README — are not task state and stay where they are.

**Records from earlier versions.** Earlier versions used the same core names (where present: `PLAN.md`, `PROGRESS.md`, `NOTES.md`, `archive/`) inside `.task/`, so they are easy to find; only the format changed. On resume and before creating a record, check the task's `.task/`, the workspace-root `.task/`, and any `PLAN.md`/`PROGRESS.md` at the task directory, record root, or workspace root for old-format records: plan steps only in `PLAN.md` (no `PROGRESS.md` `## Plan` checklist), old State fields (for example missing `Owner`/`Owner-Epoch`/`Lease-Expires`/`Workers`/`Reuse`/`History`, or missing `Record root`/`Task dirs` where the identity rules below require them), or old `archive/<FILE>-YYYY-MM-DD.md` snapshots. Treat one as this task's record and migrate it in place before continuing, but only if you are its owner, an authorized successor under the ownership and lease rules below, or the sole writer of an ownerless legacy record under the older single-writer model (who becomes `Owner` at `Owner-Epoch: 1` with a lease): move it to the right record directory and root; move its steps into the `PROGRESS.md` checklist preserving done state, and leave `PLAN.md` with intent and decisions only; fill in the current State fields (ownership and lease rules below apply); keep every existing log entry, decision, and note; leave old archive snapshots untouched and point to them from `History`; log the migration with a real timestamp. Then apply the tracking rule above if the record was ignored or untracked.

**Old and new coexist.** If an old and a newer record describe the same task — for example a root or workspace-root record plus `.task/<slug>/`, or an old step list beside a new checklist — do not keep both live or discard one. Merge them only if you are the canonical record's owner, an authorized successor under the ownership and lease rules below, or the sole writer of an ownerless legacy canonical record under the older single-writer model (who becomes `Owner` at `Owner-Epoch: 1` with a lease), into one canonical record in the task's record directory under its record root (keep the existing `.task/<slug>/` if there is one; otherwise `.task/`): union the logs, decisions, checklist, and notes; mark a step done only when evidence exists; rebuild the State from current facts; carry over auxiliary artifacts from the superseded record (`sources/`, `scripts/`, old `archive/` snapshots, worker journals and reserved output directories) into the canonical record or point to where active-worker material stays in place, never editing or deleting snapshots or journals, and update any `NOTES.md`, `History`, or decision pointers to moved artifacts. Preserve the superseded files' current content and history — commit them first if tracked, or take the fallback snapshot if untracked — before removing them; log the merge; keep the `AGENTS.md` pointer aimed at the surviving record. Different tasks keep separate records.

**Other ledgers.** A plan-execution checklist, a research log, or a TODO file is not a substitute for the progress view and the resume path. Keep the record directory as the one place that says what the plan is, what is done, and where the task stands, and point at the other files instead of copying them.

## Record stamps

Every active record file (`PLAN.md`, `PROGRESS.md`, `NOTES.md`, and each worker journal) carries a visible stamp so a separated copy or archived snapshot can be matched back to its workspace state. Place it at the top, directly under the title:

```markdown
> Record stamp — updated 2026-12-28T15:30+0800 · tracking: local (untracked) · root `/path/to/repo` (`main` @ `0123456789abcdef0123456789abcdef01234567`) · task `.worktrees/feat/` (`feat` @ `fedcba9876543210fedcba9876543210fedcba98`)
```

Use `tracking: tracked`, `local (untracked)`, or `record-local git`; list each task directory when there are several, and write `no git` when a directory is not in a repository. Capture the stamp timestamp with `date +%Y-%m-%dT%H:%M%z` and each commit ID with `git rev-parse HEAD` (full 40-character ID, not a short abbreviation) in the same shell call that updates the file; include branch and worktree/root path. Update the stamp in place whenever the file changes; never invent a timestamp or commit ID. The full ID, timestamp, branch, and path let a successor relocate the work with `git worktree list`, branch checks, or `git reflog --date=iso` after moves or history rewrites, even though an untracked record is absent from git. On an existing record without a stamp, add one on the next update. Worker journals are append-only: put the stamp once at creation and add `Head: <full commit ID> @ <captured time>` to each appended entry instead of rewriting the header.

## Worktrees and rewritten history

- A local record for a linked-worktree task lives only in the main checkout's `.task/`; never copy it into the worktree or commit it from the worktree branch. Deleting or rewriting the worktree leaves the record and its snapshots intact.
- Rebase, amend, reset, cherry-pick, squash, branch rename, or force-move rewrites only git; the untracked record stays put. After one, update the record stamps and State to the actual new branch/path/full commit ID (fresh timestamp), append a `reconciled:` log entry naming the rewrite and old→new IDs, and keep every old entry. Old IDs remain historical pointers: inspect them with `git show <old-id>` or `git reflog --date=iso` while still present; never call the work lost just because the old ID is no longer on the branch.
- The same branch/worktree with a changed commit ID is a history rewrite to reconcile, not a wrong checkout; a different branch or path means find the right checkout first.
- A worker whose worktree branch is rewritten appends a new journal entry with its new head and time; the owner reconciles shared State after integration.

## Nested directories and multiple repositories

The **workspace root** is the agent's shared workspace; it need not be a git repository. A task may run inside a nested directory that is its own git repository, while the agent's workspace is a common parent. The record follows the task's **owning repository**: the nearest git repository enclosing the task's working directory that lies inside the workspace. That repository's **main checkout** is the **record root** — where `.task/` lives.

- **One repository inside the workspace.** Use its main checkout as the record root. A task in `workspace/api/` where `api` is its own repository records under `workspace/api/.task/` (or `.task/<slug>/`), not `workspace/.task/`. A nested repository wins over an enclosing parent repository.
- **Find it.** From the task's working directory, run `git -C <task-dir> rev-parse --show-toplevel`. If that is a linked worktree, use the main checkout instead: the first entry from `git worktree list --porcelain`. The canonical record lives there; a linked worktree does not get its own authoritative `.task/` copy. Give workers the absolute record path from the record root.
- **Fallback to the workspace root.** Use the workspace root as the record root when the task spans several repositories, or when the task directory is not inside a repository that is itself inside the workspace. A repository that encloses the workspace from above is not a record root.
- **Namespaces.** Each record root has its own `.task/` namespace. A nested-repo task does not share `workspace/.task/` with other repositories or with workspace-level tasks.
- **Pointer and resume.** Put an `AGENTS.md` pointer at the record root only for tracked records or no-git workspaces (see Layout), not necessarily the workspace root. On resume, resolve the record root first, then match `<record-root>/.task/PROGRESS.md` or `<record-root>/.task/*/PROGRESS.md` against the slug and `PLAN.md` goal (use the pointer if present); do not scan sibling repositories. If a record for a nested-repo task sits at the wrong root, move it to the task repo's record root before continuing (see "A record already exists elsewhere").

## Concurrent and parallel work

**One record has one writer.** The record's **owner** (normally the coordinator or integrator) is the only agent that edits the record directory's shared files: `PLAN.md`, `PROGRESS.md`, `NOTES.md`, the shared `sources/` tree (excluding assignment-reserved worker subdirectories), `scripts/`, and `archive/`. The owner also edits the `AGENTS.md` pointer. Parallel workers contribute through their own journals and any worker-owned output directory assigned to them; they never edit the shared files — not even to append a log line.

- **Set up before dispatch.** The owner adds `Owner: <agent-id>` and each assignment to `Workers:` in the State block before launching workers. Each assignment gives the worker its id, the absolute path to the canonical record directory, its step or scope, its journal path (`<record-dir>/workers/<agent-id>.md`), and any worker-owned output directory reserved for it (for example `sources/<agent-id>/`). The worker creates its journal there with the assignment as the first entry; the owner does not write it.
- **Dependencies and scopes.** Dispatch only steps whose prerequisites are already integrated, and give each worker a disjoint set of files. Overlapping work is sequenced or assigned to one worker, and the owner's own in-flight files are disjoint from active workers' files. A worker that discovers an unmet dependency records `blocked` with what it needs; the owner sequences or resolves it.
- **Worker journal.** Within the record, a worker owns only its own journal and any output directory the assignment explicitly reserves for it (for example `sources/<agent-id>/` for research). It appends (never rewrites) to the journal: assigned step/scope, worktree or branch, changed files, evidence, blockers, status, and next action. A journal has one writer: its worker. Any reserved output directory has the same one-writer rule: the owner may read and promote it, but never edits or deletes it. The journal lives in the canonical record directory at the absolute path from the assignment, not in a worktree-local `.task/`. A worker that finds extra work reports it to the owner instead of claiming it or editing the shared files.
- **Integration.** The owner reads the journals, verifies the results, and updates the checklist, log, State, and `NOTES.md`. Name the worker and evidence in the log. The checklist stays the single source of truth; worker journals show work in flight.
- **Separate tasks.** Different tasks never share a record directory. A single task may use `.task/`; when another task is added, the second gets `.task/<slug>/` and the first may stay at `.task/`. There is no shared index file: the assignment names the record directory, or a resuming agent lists `.task/PROGRESS.md` and `.task/*/PROGRESS.md` and matches the task against the slug and the record's `PLAN.md` goal — the State block alone does not name the task.
- **Worktrees and git.** A worker's branch changes only its assigned work files; it does not carry the record or the journal (the journal lives at the record path from the assignment). The owner merges the code first, then re-reads the record and integrates the worker's results. Parallel branches must not both edit the canonical record. If a record merge conflict occurs anyway, keep both sides' log entries and worker journals, rebuild the State block from current facts, and never resolve it by discarding one side. The owner resolves code merge conflicts too, without silently discarding either side.
- **Takeover.** A record with an active owner or workers is read-only to a fresh agent. Ownership is not inferred from timestamps or an idle-looking record. The current owner records a handoff (`Owner:` changed plus a log entry); when the owner is unreachable, the user or parent coordinator may authorize the handoff in the dispatch or another explicit instruction, and the new owner records that authorization and its source in the State and log. An `agent-id` is a persistent role handle, not a session id; a handoff may reassign it. While workers are active, the owner integrates their results rather than taking over their scope. An expired lease alone is never authorization — escalate instead (see Leases and escalation).

Each worker journal is append-only, for example:

```markdown
> Record stamp — created 2026-12-19T23:10+0800 · tracking: tracked · root `/path/to/repo` (`main` @ `0123456789abcdef0123456789abcdef01234567`) · task `.worktrees/worker-a/` (`worker-a` @ `fedcba9876543210fedcba9876543210fedcba98`)

### 2026-12-19T23:10+0800 — worker-a — step 3
- Status: active | blocked | done
- Lease-Expires: 2026-12-19T23:20+0800
- Scope: ...
- Branch/worktree: ...
- Head: <full commit ID> @ <YYYY-MM-DDTHH:MM±HHMM>
- Changed: ...
- Evidence: ...
- Next: ...
```

Before the worker starts, the owner's `Workers:` line may say `assigned`. Once the worker creates its journal, the journal is authoritative for live status: `active` while it works, `blocked` if it is waiting, and `done` when it has finished; the State block records the last status the owner saw. If a worker stops without a terminal journal entry, the owner checks its journal, branch, and last evidence. Treat it as stopped only on a known session failure/end or user/coordinator confirmation, not merely a quiet journal or an old timestamp. Record that assignment as `abandoned` in `Workers:` with a log entry; the journal stays untouched and its last status remains historical evidence. `abandoned` is the owner's terminal status for that engagement. If the evidence fully satisfies the assignment, verify and integrate it normally and record the missing terminal entry as the gap. Otherwise leave the unfinished work visible and assign a replacement with a new id and journal (for example `worker-b-2`); never append to a prior worker's journal.

## Leases and escalation

Leases are advisory: not locks, and not proof of life. A lease-enabled record records `Owner-Epoch` (starts at 1; increments only on an authorized owner change) and `Lease-Expires` in the State; each active worker records `Lease-Expires` in its journal. New or updated records use leases; a legacy record without lease fields follows the older rules until its owner adds them. Renew your lease in the same update as every durable checkpoint. Keep the horizon short — default 15 minutes, and never more than 1 hour without a stated reason. Set it to at least the expected gap to the next checkpoint plus a small margin; before a known long-running operation, set it to cover that operation and record why. There is no background checker: expiry is noticed when someone next reads the record.

- **Expiry is a signal, not a death certificate.** An expired lease must not change `Owner`, `Owner-Epoch`, `Workers:`, the checklist, or files by itself.
- **Escalate visibly.** A worker or reader who finds a serious anomaly (expired lease, missing owner, lost worker, or a blocker that needs authority) stops before starting new work and reports it to the owner/coordinator — or to the user when the owner is the missing party. The reporter puts the request in the first line of the user-facing message. If you are the record owner (or the authorized new owner after a recorded handoff), also put a short, self-contained `ACTION NEEDED` block at the very top of `PROGRESS.md`, above the State. A reader without write authority does not edit the shared record; its first-line report is the escalation, and the expired lease/state remains the signal for the next reader. Use the harness's blocking-question mechanism if one exists. Do not bury it in the log, a journal, or a long report.

  ```markdown
  > ## ACTION NEEDED — 2026-12-19T22:56+0800
  > - Event: owner lease expired; no newer checkpoint or evidence
  > - Needs decision: authorize takeover (`<agent-id>`) / continue waiting / reassign
  > - Waiting since: 2026-12-19T22:41+0800
  > - If no reply: the record stays read-only; nothing is taken over, deleted, or archived
  ```

- **Who may resolve it.** For an unreachable owner, only the user or the owner's parent coordinator (or another user-designated backup) can authorize a takeover. While an `ACTION NEEDED` block is unresolved, do not start new work on the record. After an authorized takeover, increment `Owner-Epoch`, set `Owner`, renew `Lease-Expires`, and log the authorization and its source. Before writing, check the current `Owner` and `Owner-Epoch` against the epoch you held; if they changed, stop and treat the record as read-only.
- **No reply is not consent.** If the user stays silent, keep `Position: blocked — awaiting user decision`, keep the block, and wait. Do not take over, delete, archive, close, or reassign work. Leave ownership unchanged; only the record owner may write or remove the block and record the user's answer in the log, and a reader without write authority reports and waits. If the harness supports scheduled reminders, re-surface the same alert at a low frequency; otherwise the next reader or resume repeats it. Act on a timeout only if the user explicitly recorded that authorization in the task.
- **Stopping the lease.** When you finish, hand off, or pause for a decision, set `Lease-Expires: none`; an unresolved `ACTION NEEDED` block records why work is paused. A record without lease fields follows the older rules; absence is not an expired lease. On the first authorized takeover of a legacy record, set `Owner-Epoch: 1`; leases begin at that new epoch.

## PLAN.md — intent and decisions

Begin the file with the record stamp (see Record stamps). Then goal (what done looks like), success criteria, out of scope, constraints, and a **Decisions** list: each item timestamped, with what was decided, why, and what was rejected. Keep the ordered execution steps in `PROGRESS.md` so there is one checklist, not a second copy here.

Rewrite `PLAN.md` when the truth changes. A new instruction reshapes goal, scope, and decisions in place — never add an "Update" line or an "Amendments" section. Superseded versions live in git (or the fallback archive); the Decision entry says what changed and why.

## PROGRESS.md — plan, state, and log

The record owner keeps a state block at the top (below any unresolved `ACTION NEEDED` block), rewritten in place; then the **whole plan as a checklist**; then the log. The checklist is the single source of truth for the ordered steps: keep every step visible, mark finished ones `[x]`, and never hide the overall plan while showing only the current step.

```markdown
> Record stamp — updated 2026-12-19T22:56+0800 · tracking: local (untracked) · root `/path/to/repo` (`main` @ `<full commit ID>`) · task `.` (`main` @ `<full commit ID>`)

## State — 2026-12-19T22:56+0800

- Workspace: /path/to/workspace (not a git repository, or branch + short HEAD when it is the record root)
- Record root: /path/to/workspace/api (main checkout; branch, short HEAD)  # omit when same as Workspace
- Task dirs: `api/ (main @ abc1234)`, `web/ (main @ def5678)`  # relative to Record root; omit only when task == record root
- Owner: <agent-id> — sole writer of this record
- Owner-Epoch: 1
- Lease-Expires: none | 2026-12-19T23:16+0800
- Workers: none | <agent-id>: step <n>, <status>, `<journal path>`
- Position: step 3 of 6 — <what this step is>
- Next action: <one executable action for the owner: the file or command, and the expected result>
- Blockers: none | what is needed, and from whom
- In flight: files being changed or commands being run right now (prefix with `<agent-id>` when parallel)
- Reuse: `NOTES.md` — <N items>, last checked <time>
- Verified: <command> → <result> @ <time>
- History: `git log -p -- <record-dir>/` (tracked) | `archive/<timestamp>/` (local)

## Plan

- [x] 1. <completed step>
- [x] 2. <completed step>
- [ ] 3. <current step>
- [ ] 4. <remaining step>
```

When `Record root:` is absent, `Workspace:` is the record root: include the owning repo's branch and short HEAD when it is a git repo (the legacy single-repository form), or `not a git repository` when it is the shared parent. When they differ, `Workspace:` names the shared parent and `Record root:` names the owning repo's main checkout with its branch and short HEAD. `Task dirs:` lists task working directories relative to the record root unless the task is exactly the record root; it is required for a nested-repo, linked-worktree, or multi-repo task and names each repo's branch and short HEAD (for example `api/ (main @ abc1234), web/ (main @ def5678)`). Use the record stamps for full commit IDs and capture times.

In a parallel task the State block belongs to the owner: list every active `Workers` assignment and journal there, and keep `Next action` as the owner's next action. A worker's write-ahead, status, and next action live in its own journal. Log entries that integrate worker results name the worker (for example `### … — worker-a — <what changed>`).

Below the checklist, one entry per substantive step:

```markdown
### 2026-12-19T22:56+0800 — <what changed>

- did X; `command` → result
- surprise: Y behaves differently from what the plan assumed
```

**Timestamps:** run `date +%Y-%m-%dT%H:%M%z` in a shell call you are already making and paste the output. Format is `YYYY-MM-DDTHH:MM±HHMM` — date, time, and offset. Never estimate, round, or invent a time: `00:00`, a bare date, or yesterday's clock are fabrications, not shortcuts — they make stale state look fresh. If you genuinely cannot run a command this turn, write `time unknown` and never a guess.

Log outcomes, not intentions.

**Write-ahead:** before a substantive step, the owner sets `Next action` (or records the worker assignment and journal in `Workers`) to the work about to start; after it, the owner appends the log entry, ticks or updates the checklist, and advances the block. A worker does the equivalent in its own journal: status and next action first, outcome and evidence after. The step in flight is then always what a recovery sees, so a kill mid-step leaves an accurate pointer instead of a false "done". Forced updates: anything that changes the workspace, anything risky or irreversible, anything long-running, and every context boundary. Batch trivial steps.

**Interruption:** on any stop, cancel, or context boundary, the owner updates the state block and checklist first, then stops; a worker updates its journal first.

## NOTES.md — reusable know-how

Begin the file with the record stamp (see Record stamps). Three short sections; record anything a successor would otherwise pay to rediscover:

- **Assets** — a script or command that works: path, invocation, what it produces, when verified.
- **Access** — where things are and how to reach them: file locations, URL patterns, auth or token locations, encodings, pagination, rate limits.
- **Traps** — what misleads and why: a page that looks current but is stale, a decoy file, an endpoint that returns success with empty data.

The owner writes this file; workers put candidate findings in their journals for the owner to verify and promote.

**Every item carries a time and a trust mark:**

```markdown
### 2026-12-19T23:10+0800 verified — fetch the vendor spec
`curl -L <url> -o <record-dir>/sources/spec/original.html` → 200, 44 KB.

### 2026-12-19T23:10+0800 unverified — the docs claim page 2 starts at offset 100
```

`unverified` is a hypothesis, not a fact. A lesson with no time and no trust mark is unverifiable and will mislead.

**Notes drift.** Before relying on an item, re-test it cheaply — run the command, fetch the URL, open the file. If it no longer holds, add a dated `superseded` line saying what changed and the current truth. Do not silently delete or quietly use a stale item. Prune it only under the archiving rule below.

Keep task-specific scripts in the record's `scripts/` directory and point at them here; do not paste code into the record. Installed tools still go in `.envs/` (see `env-isolation`).

## History and archiving

- **Use git first.** With the record tracked (in the project repo or in the record-local git repo inside `.task/`), git is the archive: commit at meaningful checkpoints, and commit the current version before pruning anything so the material about to leave the active file is reachable; read old versions with `git log -p -- <record-dir>/<file>` (or `git -C <record-root>/.task log -p -- <path-relative-to-.task>` for a record-local repo). Do not duplicate those versions under the record's `archive/`.
- **Merging parallel records.** Keep both sides' log entries and worker journals; rebuild the State block from current facts instead of discarding one side (see Concurrent and parallel work).
- **Keep current truth live.** Plans, completed steps, decisions that explain the present, and current notes stay in the active files. When a specific earlier version still helps explain the current state, leave a durable pointer to it (commit and path, or snapshot path) in the `History` line or the relevant Decision — do not assume a reader will dig through git log.
- **Archive only obsolete bulk.** Condense a record only when it is both too long to read in one pass **and** some of its content no longer applies to current work. Never archive merely because a phase closed or a line threshold was crossed. Keep the overall plan and completed status in `PROGRESS.md`; move out only stale log detail or superseded material. Apply the same rule to `PLAN.md` and `NOTES.md`.
- **Archiving in parallel work.** Archive or compact only as the record owner and only after every worker is `done` with its results integrated or `abandoned` with the gap recorded (`Workers:` has no `assigned`, `active`, or `blocked` entry). Worker journals (append-only) and worker-owned output directories are evidence: never edit or delete them; include them verbatim in the archive snapshot, or leave them in place.
- **Fallback without git history.** If the record is untracked or git is unavailable, before removing obsolete material snapshot the affected active files into the record's `archive/<YYYY-MM-DDTHHMM+0800>/` and leave a pointer to it. Snapshots are never edited or deleted. Then rewrite the active files to current truth. Directory names use `date +%Y-%m-%dT%H%M%z` (no colon, filesystem-safe); timestamps inside files keep the `HH:MM` form.

Concise means no repetition and no restating the code. It does not mean dropping the identity of a file, the reason for a decision, the whole plan/completion view, or the command that proved the step.

## Resuming (cold start)

If you were dispatched as a worker, start from your assignment and your journal: its `Next` is your next action, and the shared record is read-only to you. Do not create a record or edit shared files. If the record has an unresolved `ACTION NEEDED` block, stop and report it to your owner/coordinator before continuing. The numbered steps below are for the owner or a successor checking the record.

1. Resolve the task's record root (see Nested directories and multiple repositories); if no matching record is there, check the workspace root's `.task/` for an existing one (see Layout) and read it in place for now. If the record is in an older format or old and new artifacts coexist for this task, note the needed migration or merge (see Layout) but do not edit yet. Read the top of the matching record's `PROGRESS.md` (use the record root's `AGENTS.md` pointer if one exists; local records are found directly in `.task/`): an unresolved `ACTION NEEDED` block takes precedence — repeat its request to the user/coordinator and do not resume normal work. Otherwise read the state block and overall checklist first, log only as needed. Read `PLAN.md` for goal, scope, and decisions.
2. Read `NOTES.md`: trust `verified` items provisionally, treat `unverified` ones as hypotheses, and re-test anything you are about to depend on.
3. Check identity: the workspace root and record root should match the State block, as should every branch and short HEAD named for the record root or `Task dirs` (`Workspace` is the record root when no `Record root` line exists), and the record stamps' full commit IDs, paths, branch names, and capture times. If a branch/worktree path differs, find the right checkout before touching anything. If the branch and worktree match but only the commit ID changed, treat it as a possible history rewrite — inspect `git reflog --date=iso` / `git show <old-id>` using the stamp's full ID and timestamp and reconcile below, without discarding the record.
4. Check ownership: read `Owner`, `Owner-Epoch`, `Lease-Expires`, and `Workers`. The shared record is editable only by its owner; a worker's journal is editable only by that worker — everyone else, including the owner, treats it as read-only. A handoff is valid when the previous owner recorded it, or when the user or parent coordinator explicitly authorized it; if you are the authorized new owner, increment `Owner-Epoch`, record that authorization and its source in the State and log, and renew `Lease-Expires` before writing anything else. Before writing, confirm the current `Owner` and `Owner-Epoch` match the epoch you hold; if they changed, stop and treat the record as read-only. An expired lease alone is not authorization: without a valid recorded handoff or explicit user/coordinator authorization, escalate instead of taking over. Never take over based on a stale timestamp. A record with no `Owner` line uses the older single-writer model.
5. Migrate or merge now if you are authorized under those rules (see Layout): move a wrong-root record to the record root, migrate an older-format record, and merge coexisting old/new artifacts for this task into one canonical record. If you are not the owner, an authorized successor, or the sole writer of an ownerless legacy record, leave the record read-only and report the mismatch and needed migration instead.
6. Verify cheaply: `git status`/`diff`, existence of the files the block names, and rerun the recorded verification if it is quick. A clean tree is not evidence: broken work gets committed too.
7. Reconcile: reality wins over the record. If you own the record, append a `reconciled:` entry naming the discrepancy and fix the block and record stamps; otherwise report the discrepancy to the owner. Never delete an entry because it turned out to be wrong. For a history rewrite or branch rename (see Worktrees and rewritten history), update stamps/State to the new path/branch/full ID, log old→new IDs, and keep old entries; old IDs remain historical pointers reachable via reflog while present.
8. If you own the record, act on `Next action`. If it is now wrong, fix the block and log why before doing something else.
9. Do not redo work the checklist and log mark done. Do not reverse a recorded decision without a new decision entry saying why.

## Finishing

The owner ticks the completed steps in the overall checklist, puts the evidence (tests, paths, links) in the block, and keeps the record. Set `Position: complete` only when the checklist is fully ticked and every `Workers:` entry is `done` with its results integrated or `abandoned` with the gap recorded; also set `Lease-Expires: none`. Delete nothing. Leave any `AGENTS.md` pointer in place: it describes the record's entry and core files, not transient status. Local records have no pointer to maintain.

## Rationalizations

| Excuse | Reality |
|---|---|
| "It's a short task, I'll finish it" | You cannot see the interruption coming. Ten lines now beats a lost hour. |
| "I only have a few calls left; I'll record at the end" | Budget pressure is when the record matters most. |
| "The code and git log show what I did" | They show what changed — not why, what was rejected, or what is half-done. Keep the intent and live state in the record; git preserves old versions. |
| "I'll write it once I have real progress" | A kill mid-step then leaves no pointer. Write ahead, not behind. |
| "There's already a PROGRESS.md here" | Keep one source of truth: move it into the record directory before reading it further. |
| "The old record still works; I'll leave it in the old format." | Migrate it before continuing: without the checklist, current State fields, and tracking, a cold successor cannot safely resume or recover its history. |
| "I'll start a new record for this task and leave the old one alone." | One task has one record. Merge old and new artifacts into the canonical record; do not leave stale copies live or discard their logs and evidence. |
| "The repo has a `.gitignore` entry for `.task/`, so I should remove it and track the record" | Do not introduce a new record into an existing repo's history unless the repo already tracks task records, the user asks, or the record is the deliverable. Keep local records visible in `.gitignore` and use snapshots. |
| "Committing `.task/` is harmless; git history is easy to change" | The existing repo's history matters. Keep new records local by default; a no-repo workspace may use git inside `.task/` for record history because there is no prior repo history to pollute. |
| "This software task has several files/steps, so it needs a record" | Routine single-session code changes are preserved by commits, tests, and code comments. Create a record only for the When to Use triggers or when the user asks. |
| "Add a task-record pointer to tracked `AGENTS.md` for this local/worktree record too" | Local `.task/` is not in git and `AGENTS.md` is branch-tracked; keep local records out of `AGENTS.md` and discover them directly in `.task/`. |
| "History was rewritten, so the record's commit ID is stale and the work is lost" | The untracked record stays put; reconcile old→new IDs from reflog/current branch, stamp full ID + time, and log `reconciled:`; old IDs stay historical. |
| "The workspace root is where `.task/` goes, even for a task in `api/`." | If one git repo inside the workspace owns the task, its main checkout is the record root: `workspace/api/.task/`, not `workspace/.task/`. The workspace root is only for tasks with no single owning repository inside the workspace (multi-repo, out-of-repo, or only an enclosing repo above the workspace). |
| "A linked worktree can own its own `.task/` copy." | The canonical record lives in the owning repo's main checkout; a linked worktree does not get its own authoritative `.task/`. Give workers the absolute record path. |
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
| "I'll paste the working script into the record" | Point at `scripts/<file>` in the record; pasted code goes stale and bloats the record. |
| "Two agents can both append to PROGRESS.md; git will merge it" | State and checklist are rewritten in place, so concurrent writers lose or corrupt each other's updates. Workers append to their own journals; only the owner writes the shared record. |
| "It's only one log line — the worker can write it" | The shared record has one writer. The worker's entry belongs in its own journal; the owner integrates it. |
| "The owner has not updated in a while — I'll take over" | Ownership is not inferred from timestamps or idle-looking state. Treat an active owner's record as read-only until a handoff is recorded. |
| "On a merge conflict I'll pick our side" | Both sides' log entries are evidence. Keep them, rebuild the State block from current facts, and never discard a side. |
| "The worker seems gone — I'll reuse its id and journal" | A worker id is one engagement and one journal. Record the old assignment as `abandoned` in `Workers:`, then give a replacement a new id and journal. |
| "Two workers can share the same file; git will sort it out" | Give parallel workers disjoint file sets or sequence the work. The owner resolves any code merge conflict without silently dropping a side. |
| "The checklist is done, so the task is complete" | Only when every `Workers:` entry is `done` with results integrated or `abandoned` with the gap recorded. |
| "The lease expired, so I can take over" | Expiry is a signal to escalate, not a death certificate or authorization. The user or parent coordinator must authorize; otherwise keep the record read-only. |
| "The user has not replied for a long time — silence is consent" | Silence is not consent. Keep `Position: blocked — awaiting user decision`, keep `ACTION NEEDED` visible, repeat it on resume; do not change owner or delete. |
| "I'll set a day-long lease so I do not have to renew" | Keep leases short and renewable: default 15 minutes, no more than 1 hour without a stated reason; set the expiry to cover a known long step. |
| "I put the warning in the log, that is enough" | No. `ACTION NEEDED` belongs at the very top of `PROGRESS.md` and in the first line of the user-facing message. |

## Red Flags — stop and fix

- "I'll write it up at the end." / "The code speaks for itself." — the end may never come, and the next agent lacks your context.
- `PROGRESS.md` has no overall plan checklist, or completed items disappear from it.
- `AGENTS.md` is ignored, overwritten, or filled with the plan/status instead of a short pointer.
- A new task record is committed into an existing repo's history without established tracking or a user/project request, or a local record is hidden with `.git/info/exclude` instead of `.gitignore`.
- A routine single-session software task creates `.task/` without an explicit request or a When to Use trigger.
- A local/untracked record adds `.task` to tracked `AGENTS.md`, or a linked-worktree branch carries `.task/`.
- A record file lacks its stamp, uses a short/guessed commit ID, or a rewritten history is not reconciled with old→new IDs.
- A single nested-repo task recorded at the workspace root, or its pointer only at the workspace root.
- A record (or worker journal) inside a linked worktree instead of the owning repo's main checkout.
- A missing or wrong record-root identity when the record root differs from the workspace root.
- A record's `archive/` duplicates history that git already tracks.
- Archiving triggered by a closed phase or line count alone, without obsolete content.
- Current, still-relevant plan, decision, or note content is dropped just to shorten the file.
- An old version that explains the current state is left undiscoverable with no pointer.
- `Next action` names a topic ("continue implementation") instead of one executable action.
- Any bare date, or a `Verified` line with no time; a time that did not come from `date`.
- A state timestamp older than the newest log entry — the block is stale.
- Appending `## Update` or an "Updated …" line instead of restructuring.
- Two progress files: a root `PROGRESS.md` kept alongside `.task/`, or a root `PROGRESS.md` still being edited.
- A record from an earlier version is left unmigrated, or old and new records for the same task remain both live instead of being merged (or one is discarded without its log/decision evidence).
- A `NOTES.md` item with no time or no trust mark, or an `unverified` item used as fact.
- Deleting a superseded note silently instead of dating the correction or archiving it under the rule.
- An untracked record is condensed without a snapshot/durable history pointer.
- A takeover that edits before checking identity and verification.
- Two agents write the same record's `PLAN.md`, `PROGRESS.md`, `NOTES.md`, or `AGENTS.md` pointer while work is parallel.
- Parallel work has no `Owner`/`Workers` entries, or a worker has no journal of its own.
- A worker edits a shared record file ("just one log line").
- A record merge resolves a conflict by discarding one side's log entries.
- A takeover of an active record without a recorded ownership handoff.
- Parallel assignments overlap on files, or a worker edits outside its assigned files.
- A replacement worker reuses a prior worker's id or journal.
- `Position: complete` while a `Workers:` entry is still assigned, active, or blocked, or an abandonment has no log entry.
- An expired lease is treated as proof of death or as authorization to take over.
- An unresolved `ACTION NEEDED` block is buried in a log/journal instead of at the top of `PROGRESS.md` and in the first line of the reply.
- The user's silence is treated as consent, or ownership, scope, or task state changes while `ACTION NEEDED` is unresolved (other than recording the answer and removing the block).
- A lease-enabled active record has no `Lease-Expires`, a lease longer than 1 hour without a stated reason, or an old owner writes after `Owner-Epoch` changed.
