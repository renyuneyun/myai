---
name: supervised-research
description: Use when running a long-duration research, co-development, or design-discussion program with a user across multiple feedback iterations — especially when feedback is incremental or partial, goals and findings must stay current across sessions, multiple explorations may run in parallel or be abandoned, or the agent must keep working while the user is unavailable.
---

# Supervised Research

## Overview

**Core principle:** living brief + plan hold current truth; capture feedback before interpreting it; history is frozen evidence, not direction. As a supervised student: keep explicit guidance directional, make review cheap, keep safe work moving while the user is away.

## When to Use

- Long-running research, co-development, or discussion programs with repeated feedback and multiple sessions.
- Parallel/paused/abandoned explorations, a feedback inbox, or long periods without the user.
- Not for single-turn lookups or one-shot tasks.

## Required sub-skills

- **REQUIRED SUB-SKILL:** `task-record` always — use its record root, canonical record dir, owner/worker protocol, leases, logs, resume, and history; do not replace its ledger.
- **REQUIRED SUB-SKILL:** `research-rules` whenever online sources are gathered/verified/cited; not needed for pure local/code/math/discussion work. Its `sources/` and `sources/INDEX.md` stay authoritative.
- If unavailable, apply core rules directly.

## Bootstrap and adoption

For a new program or an existing project with another legacy layout, read `references/bootstrap-and-adoption.md` before creating or reorganizing files. Core rule: preserve legacy files in place, synthesize current truth into living files with pointers, and archive existing feedback verbatim before redirecting the user to `FEEDBACK_INBOX.md`.

## Record layout and authority

All paths are under `<record-dir>` (`.task/` or `.task/<slug>/`). Living files stay flat beside `PLAN.md`/`PROGRESS.md`:

| Path | Role |
|---|---|
| `PLAN.md` | task-record: authoritative goal, scope, decisions |
| `PROGRESS.md` | task-record: state, checklist, log |
| `NOTES.md` | task-record: reusable know-how |
| `USER_GUIDANCE.md` | user-owned goals/preferences/constraints; agent consults, append-mostly |
| `RESEARCH_BRIEF.md` | living user-facing brief; must agree with `PLAN.md`/`PROGRESS.md` |
| `FEEDBACK_INBOX.md` | stable user write surface for pending feedback |
| `EXPLORATIONS.md` | living exploration register (when multiple/parallel or abandoned explorations exist) |
| `iterations/NNN-YYYY-MM-DD-<slug>/` | frozen `REPORT.md` + verbatim `feedback.md` |
| `explorations/<id>/` | optional per-exploration artifacts |
| `sources/`, `workers/`, `scripts/`, `archive/` | task-record / research-rules |

If `RESEARCH_BRIEF.md` conflicts with `PLAN.md`/`PROGRESS.md`, they win — fix the brief. `USER_GUIDANCE.md` is user-owned and authoritative for stated goals/preferences; `PLAN.md`/`PROGRESS.md` govern operational plan/state. Surface conflicts in `RESEARCH_BRIEF.md` `Needs your attention`; append dated entries to `USER_GUIDANCE.md`, never silently rewrite user text (`references/user-guidance.md`). Link detail instead of duplicating; packets never replace task-record logs/`sources/`.

## Living file formats

Templates and full field lists are in `references/file-formats.md`; use them when creating or updating files.

- **`USER_GUIDANCE.md`** — user-owned goals/preferences/constraints/standing directions; consult before planning/review; append confirmed updates with source/time, preserve wording, never silently rewrite; conflicts go to `Needs your attention` (`references/user-guidance.md`).
- **`RESEARCH_BRIEF.md`** — current brief and **single durable user-facing review surface** (template in `references/file-formats.md`): status line; timestamped self-contained **Needs your attention** items; **FYI / proceeding on assumptions**. Update every iteration; on conflict `PLAN.md`/`PROGRESS.md` win.
- **`FEEDBACK_INBOX.md`** — stable freeform user inbox; announce path in every review message. Copy pending text **verbatim** into the iteration's `feedback.md` (channel/time), re-read before clearing, then reset to header + pointer + empty `## New feedback`. Never delete unarchived text; pending text is not a decision; record chat feedback likewise (verbatim or marked paraphrase + channel/time).
- **Iteration packets** — `iterations/NNN-YYYY-MM-DD-<slug>/REPORT.md` begins with literal first line `> HISTORICAL — NOT CURRENT. Current direction is in RESEARCH_BRIEF.md and PLAN.md.`, and records a **per-item disposition** for every consumed feedback item; `feedback.md` holds verbatim feedback. One feedback-to-review cycle is one iteration; an autonomous continuation gets the next packet labelled "no new user feedback". Frozen packets are never rewritten.

## Iteration protocol

1. **Intake:** read living files including `USER_GUIDANCE.md`; archive pending inbox/chat feedback verbatim into the iteration packet; triage directives, corrections, answers, questions/ideas, ambiguity. Feedback may arrive late or cite an older report — reconcile against current living state, not an old snapshot.
2. **Reconcile:** record explicit guidance in `PLAN.md` Decisions with time + source (`user-directed`, `evidence`); use `agent-assumption` only for a reversible operating choice made on agent judgment (e.g., a safe default). Append durable user goals/preferences from feedback to `USER_GUIDANCE.md` with source/time and feedback pointer; never silently rewrite it; surface guidance conflicts in `RESEARCH_BRIEF.md` `Needs your attention` (`references/user-guidance.md`). Silence is not approval: only explicit feedback changes agreed goals; uncommented areas keep prior goals while bounded aligned exploration continues. Hedged/ambiguous guidance stays a Working assumption in `RESEARCH_BRIEF.md`, not a decision. Newest explicit guidance wins; reconcile late/old-report feedback against current state and apply only what fits. Handle conflicts under Disagreement.
3. **Plan:** choose highest-value aligned work — user-commented items and bounded proactive exploration; write ahead in `PROGRESS.md`/`EXPLORATIONS.md`.
4. **Work:** use `research-rules` for online sources; follow task-record write-ahead/checkpoint rules; isolate explorations below.
5. **Synthesize:** update living files; freeze `REPORT.md`/`feedback.md`; update the brief's review surface; write the review message per `references/file-formats.md` (top status line; self-contained timestamped attention items mirrored from the brief; FYI separate; no routine approval asks).
6. **Continue or stop:** a checkpoint is a progress report, not a stop gate. If a safe aligned next step remains and no ask-threshold decision blocks it, continue in the same turn/session and say `No reply needed — continuing with <X>`. Stop/yield only for reasons in `references/autonomy.md` (goal met/marginal work, queued decision without safe default, time/turn/context/harness limit, user-requested pause/cadence, explicit stop); if a limit/cadence stops you while safe work remains, state reason and resume action with no user decision implied. Renew the lease when continuing; if paused with no safe work, set `Lease-Expires: none` per task-record.

## Parallel explorations and worktrees

Read `references/explorations.md` for exploration status meanings, workspace placement, and worktree cleanup. Core rules:

- Canonical record lives in the owning repo's **main checkout**; linked worktrees never own `.task/`, living docs, or iterations.
- Code explorations use separate linked worktrees/branches registered with path, branch, base commit, owner, status; pure research artifacts go under `<record-dir>/explorations/<id>/` (or reserved worker output).
- Follow task-record's single-writer owner/worker protocol: owner alone edits shared docs; dispatched workers get fresh ids and append-only journals at `<record-dir>/workers/<agent-id>.md`, read living docs read-only, write only journal + assigned worktree/output; owner never writes/fabricates worker journals and integrates code before docs.
- Outcomes and cleanup: promote concluded results to brief/plan/NOTES; keep active/parallel visible; record paused/blocked waits; record abandoned reason/time/evidence pointers; record branch/base/latest commit before removing any worktree; never silently delete an unrecorded exploration.
- Independent programs keep their own `.task/<slug>/` and never edit this program's files; keep the repo `AGENTS.md` pointer generic per task-record.

## Autonomy, review, and disagreement

**Default: keep safe aligned work moving without asking; user absence is normal** (`references/autonomy.md`).

- **Proceed without asking:** in-scope, reversible, bounded-impact work — verification, analysis, drafts, local experiments, records, option briefs, agreed continuation lines. Reversible includes recoverable files (e.g. prior content committed in git or backed up); git does not protect untracked files, uncommitted edits, or external side effects.
- **Ask/pause only when necessary:** goal/scope/priority change; conflict with explicit guidance or a user-reserved decision; irreversible/external/public/spend action; material budget/access limit; materially divergent interpretation. Pause only that thread; keep other safe threads moving. Keep proactive exploration bounded (few active).
- **Safe defaults:** a reversible, in-scope, bounded default may proceed as an explicit `agent-assumption`/Working assumption with how to reverse, shown under `FYI / proceeding on assumptions` (or `Proceeding on safe default (reply to veto)` for a real decision); never call it `user-directed`, treat silence as approval, or change agreed goals. Otherwise `Waiting for you` and wait on that thread; attention items carry full timestamped fields.
- **Stop/review:** continue while the next step adds value; stop/yield only per `references/autonomy.md`. Review output: top status line; **Needs your attention** first only for real decisions/blockers — each self-contained and timestamped with context, question, options, recommendation, safe default, status, exact `path#section` pointer; then **FYI / proceeding on assumptions**, direction, delta, next step, pointers. Canonical in `RESEARCH_BRIEF.md`; chat mirrors attention items. Report routine work; no approval asks; content decisions go in brief + `PROGRESS.md` State, never task-record `ACTION NEEDED`/read-only except ownership/lease anomalies or explicit blocking escalation.
- **User may be wrong / regressions:** preserve evidence; put the concern with evidence + recommendation in the next review message and `RESEARCH_BRIEF.md` `Needs your attention` (not only logs), keeping other safe threads moving. Execute clear reversible user-directed changes as `user-directed` in `PLAN.md` with risk/revisit condition; pause irreversible, costly, or goal-breaking changes and ask. Never silently obey, ignore, delete evidence, or quietly revert.

## Common mistakes and rationalizations

| Excuse | Reality |
|---|---|
| "User is away, so stop everything." | Continue safe aligned work; queue decisions. |
| "Keep processed feedback in the inbox." | Archive verbatim to frozen `feedback.md`; reset the living inbox. |
| "I'll make a custom archive folder / skip the report." | Use the exact `iterations/NNN-.../REPORT.md` + `feedback.md` packet. |
| "User said 'probably', so record it as a decision." | Hedged guidance is a Working assumption until confirmed. |
| "Old note says only A, so follow it." | `RESEARCH_BRIEF.md` + `PLAN.md` are current; old records are historical. |
| "User said delete, so delete the evidence." | Preserve evidence; queue irreversible/contradictory changes and raise concern. |
| "I did it, so I'll write worker-b's journal." | Worker journals belong only to dispatched workers; owner work uses register/artifacts/log. |
| "The worker can update the living brief." | Shared docs have one writer: the owner; workers write only journal + reserved output. |
| "User guidance is stale; rewrite it to match current plan." | Append a dated superseding entry + pointer; document conflict, never silently edit user text. |
| "Any question needs `ACTION NEEDED`/blocked record." | Content decisions go in `Needs your attention`; keep safe work moving. |
| "I'll ask the user to review all items." | Report routine items; surface only blocking decisions with recommendation + default. |
| "Rewrite the old report for the new direction." | Frozen history stays untouched; supersede through living docs + a new packet. |
| "The review checkpoint is a natural stopping point." | Progress report, not a stop gate; if safe aligned work remains, say "No reply needed — continuing with X" and continue. |
| "Needs your attention means FYI." | Attention is only for real decisions/blockers needing input; findings and assumptions go under `FYI / proceeding on assumptions`. |
| "A link to the brief is enough context." | Every attention item is self-contained and timestamped in brief and chat: context, question, options, recommendation, safe default, status, exact `path#section` pointer. |

## Red flags — stop and fix

- Brief disagrees with `PLAN.md`/`PROGRESS.md`, or stale note/iteration treated as current.
- Feedback cleared without archived verbatim copy, or processed feedback left only in the inbox.
- No frozen `REPORT.md`, or a frozen packet/old report was rewritten.
- Hedged/ambiguous feedback recorded as a decision, or silence treated as approval.
- `USER_GUIDANCE.md` silently rewritten/deleted, or guidance/plan/evidence conflicts hidden.
- Irreversible action/evidence deletion unqueued, or untracked/uncommitted files treated as recoverable.
- `.task/`/living docs inside a worktree; owner wrote a worker journal or worker edited shared docs.
- Abandoned exploration deleted before recording reason/evidence pointers.
- Review dumps logs/asks routine approval; safe work stalled on reversible defaults while user away; silence treated as approval of goals.
- Ends a turn with a safe next step ready without a listed stop reason, asks approval for reversible work, or calls a checkpoint/limit stop `Waiting for you`.
- `Needs your attention` holds FYI/assumptions or misses timestamp/context/question/options/safe default/status/details pointer.
