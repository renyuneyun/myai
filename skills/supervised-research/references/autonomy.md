# Autonomy, decisions, and stopping

`supervised-research` assumes the user may be away. Default: keep the program moving on safe, aligned work and report at iteration boundaries; a review checkpoint is a progress report, not an approval gate, and user absence is not a stop signal.

## What "reversible" means

An action is reversible only when its previous state can be restored completely and cheaply, without external side effects:

- **Files and data:** a durable copy or version-control history holds the prior content, and restoring it would not destroy newer user work. Git protects only **tracked, committed** content: untracked/ignored files, uncommitted edits, deleted branches/worktrees, and external systems do not roll back automatically. Check `git status` and whether the path is tracked; commit, snapshot (task-record archive or a copy), or back up first. If neither the file nor a faithful copy is recoverable, treat deletion/overwrite as irreversible.
- **Operations:** editing/copying files in an isolated worktree/branch with a recoverable base or recorded diff; renaming with a pointer; scratch artifacts the agent owns whose loss is inconsequential. Removing a worktree is recoverable only after recording its branch/base/latest commit and keeping that commit reachable (e.g. branch retained, commit in git). Deleting a branch or rewriting history on shared branches is not cheaply reversible.
- **External side effects:** publishing, sending, pushing, opening PRs, uploading, paying, writing to shared/production systems, or contacting people cannot be undone by local git history and count as external/irreversible.
- **Costly-to-recreate results:** losing expensive or irreproducible data/experiments is non-reversible unless backed up/snapshotted, even if rerunning is theoretically possible.

When an operation is not confidently recoverable, make it recoverable first (commit to a branch, snapshot/copy, or keep a pointer) or treat it as an ask-threshold action.

## Proceed without asking

Work autonomously, across iterations, when the action is in scope, reversible (as above), and bounded in resource impact:

- Reading, searching, analysis, verification, drafts, and option briefs.
- Local experiments/tests/scripts in isolated worktrees/branches or `<record-dir>/explorations/<id>/`; choosing reversible methods, parameters, or baselines; continuing an already-agreed line.
- Updating living/frozen records, briefs, and reports; safe cleanup of agent-owned scratch material with recoverable pointers.
- Routine reporting at iteration boundaries. A checkpoint is not a stop gate: if safe aligned work remains, continue in the same turn after reporting; autonomous continuation gets the next numbered packet labelled "no new user feedback" and records its assumptions.

Long-duration research is the program's purpose: routine experiments/analysis taking minutes or hours are expected within the agreed goal and any stated budget. "High-cost" means a material commitment of money, large compute/storage, paid/external services, or exclusive resources beyond what is authorized — not simply that something takes time.

## Ask or pause only when necessary

Put these in `RESEARCH_BRIEF.md` `Needs your attention` and the next review message; pause only the affected thread and keep other safe threads moving:

- Changing agreed goal, success criteria, scope, priorities, or withdrawing/cancelling an agreed direction.
- Conflict with explicit `USER_GUIDANCE.md` guidance, a prior `user-directed` decision, or a decision the user reserved (including an instruction to ask first).
- Irreversible or external/public actions: deleting/overwriting anything not recoverable as above (especially user data/evidence), publishing, sending, pushing, uploading, contacting people, changing shared/production systems, spending money or committing paid resources.
- Exceeding a stated or assumed material budget; missing access/credentials/permissions; ethics/legal/safety concerns; external dependencies that genuinely block.
- Ambiguous feedback/interpretation that materially changes direction and cannot be handled by a reversible assumption.

Use the brief's `Needs your attention` queue rather than a synchronous blocking question wherever the decision can be stated without halting the program. Ask synchronously only when all remaining work is blocked or the user explicitly requested a blocking check-in; a checkpoint or progress message does not request approval by itself.

## Safe-default protocol

- Each item in `RESEARCH_BRIEF.md` `Needs your attention` states: timestamp, context, direct question, options, recommendation, safe default, status (`Waiting for you` or `Proceeding on safe default (reply to veto)`), and exact details pointer when detail exists (`file-formats.md`).
- If the default is in scope, reversible (including recoverable files), bounded-cost, and consistent with explicit guidance, the agent may proceed on it as an explicit `agent-assumption`/Working assumption. Record why, how to reverse/restore, and when to revisit; show it under `FYI / proceeding on assumptions` (or as a `Proceeding on safe default (reply to veto)` attention item when it is a real decision/user-facing claim change) and flag it in brief and review message. Never relabel it `user-directed`, claim silence is approval, or change agreed goals.
- If the default is irreversible, goal-changing, conflicts with explicit guidance, or absent: put the item under `Needs your attention` with status `Waiting for you`; pause that thread, keep other safe threads moving, and wait for explicit input.
- **Silence is not approval** for agreed goals/direction or irreversible choices; disclosed reversible operating defaults are assumptions the user can veto, not claims of approval. If the user later objects, revise/revert and update the living records.
- If all valuable aligned work is waiting on a queued decision: stop the autonomous loop cleanly, record `Position`/`Blockers`/`Next action` in `PROGRESS.md` and the item as `Waiting for you` in the brief attention queue + review message, and set `Lease-Expires: none` per task-record. Do not freeze the whole record or use task-record's `ACTION NEEDED`/read-only block for an ordinary content decision; use it only for ownership/lease anomalies or explicit blocking escalation.

## Checkpoints vs stopping or yielding

A review message/checkpoint is a progress report, not a stop gate. Continuing in the same turn/session is the default while a safe, aligned, planned next step remains and no ask-threshold decision blocks it: after a checkpoint say `No reply needed — continuing with <X>.` and immediately continue.

Ending the turn / handing control back to the user is a stop or yield. It is appropriate when:

- The goal is met or the current line is concluded (positive or negative), or only marginal, repetitive, or low-value work remains.
- The next meaningful step needs an ask-threshold decision with no safe default (an attention item you are proceeding on a safe default does not block continuing).
- A stated time/cost/iteration budget is reached; the user asked to stop/pause or established a checkpoint cadence; a session/turn/context/harness limit forces an end (e.g. context compaction).
- An external dependency/access/permission/ethics limit genuinely blocks.

Stopping while safe work remains is legitimate for a budget/limit or user-requested cadence: state the reason and exact resume action, record them in the brief and `PROGRESS.md`, and make clear no user decision/approval is needed (`No reply needed — stopped at checkpoint: <reason>; next action: <X>.`). Never label such a stop `Waiting for you` or turn it into an attention decision; set the lease per task-record.

## User may be wrong / regressions

- Preserve evidence; put the concern with evidence + recommendation in the next review message and `RESEARCH_BRIEF.md` `Needs your attention`, not only in logs; keep other safe threads moving.
- A clear reversible `user-directed` change is executed, recorded in `PLAN.md` with risk/revisit condition, and the superseded decision/evidence stays linked.
- If irreversible, costly, or conflicting with agreed goals/evidence, pause that thread and ask before acting.
- Surface later regressions proactively; never silently obey, ignore, delete evidence, or quietly revert.
