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

If `RESEARCH_BRIEF.md` conflicts with `PLAN.md`/`PROGRESS.md`, they win — fix the brief. `USER_GUIDANCE.md` is user-owned and authoritative for stated goals/preferences; `PLAN.md`/`PROGRESS.md` govern operational plan/state. Surface guidance/plan/evidence conflicts in the brief decision queue; the agent appends dated entries to `USER_GUIDANCE.md` and never silently rewrites user text (`references/user-guidance.md`). Keep detail where it lives: current truth in brief/plan, state/checklist in `PROGRESS.md`, evidence in `sources/`/`explorations/`, frozen summaries/dispositions in `iterations/`; link instead of duplicating. Iteration packets never replace task-record logs or `sources/`.

## Living file formats

Templates and full field lists are in `references/file-formats.md`; use them when creating or updating files.

- **`USER_GUIDANCE.md`** — user-owned goals/preferences/constraints/standing directions; consult before planning/review; append confirmed user updates with source/time, preserve wording/edits, never silently rewrite; conflicts go to the brief decision queue (`references/user-guidance.md`).
- **`RESEARCH_BRIEF.md`** — one-page current brief (agreed goal, explicit working assumptions, findings with evidence links, decisions needed with context/options/recommendation/safe default, next step, pointers). Update every iteration; on conflict `PLAN.md`/`PROGRESS.md` win and the brief is fixed.
- **`FEEDBACK_INBOX.md`** — stable freeform user inbox; announce this path in every review message. Copy pending text **verbatim** into the iteration's `feedback.md` (channel/time), re-read before clearing, then reset to header + pointer + empty `## New feedback`. Never delete unarchived text; pending text is not a decision; record chat feedback likewise (verbatim or marked paraphrase + channel/time).
- **Iteration packets** — `iterations/NNN-YYYY-MM-DD-<slug>/REPORT.md` begins with the literal first line `> HISTORICAL — NOT CURRENT. Current direction is in RESEARCH_BRIEF.md and PLAN.md.`, covers the fields in the reference, and records a **per-item disposition** for every consumed feedback item; `feedback.md` holds verbatim consumed feedback. One feedback-to-review cycle is one iteration; an autonomous continuation gets the next numbered packet labelled "no new user feedback" with its assumptions. Frozen packets are never rewritten.

## Iteration protocol

1. **Intake:** read living files including `USER_GUIDANCE.md`; archive pending inbox/chat feedback verbatim into the iteration packet; triage directives, corrections, answers, questions/ideas, ambiguity. Feedback may arrive late or cite an older report — reconcile against current living state, not an old snapshot.
2. **Reconcile:** record explicit guidance in `PLAN.md` Decisions with time + source (`user-directed`, `evidence`); use `agent-assumption` only for a reversible operating choice made on agent judgment (e.g., a safe default). Durable user goals/preferences from feedback append to `USER_GUIDANCE.md` with source/time and feedback pointer; never silently rewrite it; surface guidance conflicts in the brief queue (`references/user-guidance.md`). Silence is not approval: only explicit feedback changes agreed goals; uncommented areas keep prior goals while bounded aligned exploration continues. Hedged/ambiguous guidance stays a Working assumption in `RESEARCH_BRIEF.md`, not a decision. Newest explicit guidance wins; if feedback targets an older report or already-superseded instruction, note that and apply only what fits current state. Handle conflicts under Disagreement.
3. **Plan:** choose highest-value aligned work — user-commented items and bounded proactive exploration; write ahead in `PROGRESS.md`/`EXPLORATIONS.md`.
4. **Work:** use `research-rules` for online sources; follow task-record write-ahead/checkpoint rules; isolate explorations below.
5. **Synthesize:** update living files; freeze `REPORT.md`/`feedback.md`; send a concise review message with clearly marked major points and attention/decisions first (direction, delta, next step, paths).
6. **Continue or wait:** continue aligned reversible work and renew the lease when continuing; if paused with no safe unblocked work, set `Lease-Expires: none` per task-record.

## Parallel explorations and worktrees

Read `references/explorations.md` for exploration status meanings, workspace placement, and worktree cleanup. Core rules:

- Canonical record lives in the owning repo's **main checkout**; linked worktrees never own `.task/`, living docs, or iterations; the user uses only the canonical record.
- Code explorations use separate linked worktrees/branches registered with path, branch, base commit, owner, status; pure research artifacts go under `<record-dir>/explorations/<id>/` (or reserved worker output).
- Follow task-record's single-writer owner/worker protocol: owner alone edits shared docs; dispatched workers get fresh ids and append-only journals at `<record-dir>/workers/<agent-id>.md`, read living docs read-only, write only journal + assigned worktree/output; owner never writes/fabricates worker journals and integrates code before docs.
- Outcomes and cleanup: promote concluded results to brief/plan/NOTES; keep active/parallel visible; record paused/blocked waits; record abandoned reason/time/evidence pointers; record branch/base/latest commit and a recoverable pointer before removing any worktree; never silently delete an unrecorded exploration.
- Independent programs keep their own `.task/<slug>/` and never edit this program's files; keep the repo `AGENTS.md` pointer generic per task-record.

## Autonomy, review, and disagreement

**Default: keep safe aligned work moving without asking; user absence is normal** (`references/autonomy.md`).

- **Proceed without asking:** in-scope, reversible, bounded-impact work — verification, analysis, drafts, local experiments, records, option briefs, agreed continuation lines. Reversible includes recoverable files (e.g. prior content committed in git or backed up); git does not protect untracked files, uncommitted edits, or external side effects.
- **Ask/pause only when necessary:** goal/scope/priority change; conflict with explicit guidance or a user-reserved decision; irreversible/external/public/spend action; material budget/access limit; materially divergent interpretation. Pause only that thread; keep other safe threads moving. Keep proactive exploration bounded (few active).
- **Safe defaults:** queued decisions list context, options, recommendation, safe default, and whether the agent proceeds or waits. A reversible, in-scope, bounded safe default may proceed as an explicit `agent-assumption`/Working assumption with how to reverse; never call it `user-directed` or treat silence as approval of goals. Otherwise wait on that thread.
- **Stop/review:** continue while the next step adds real value; stop when goal met/exhausted, blocked without a safe default, budget hit, or only marginal work remains. Review output: clearly marked major sections, **Needs your attention** first; report routine work; batch only blocking/high-value decisions with recommendation + safe default (or state waiting). Review surface: `RESEARCH_BRIEF.md` + latest `REPORT.md` + concise chat summary; link logs/evidence. Put content decisions in the brief queue + `PROGRESS.md` State; task-record `ACTION NEEDED`/read-only is only for ownership/lease anomalies or explicit blocking escalation — don't freeze the record for a content decision.
- **User may be wrong / regressions:** preserve evidence; put the concern with evidence + recommendation in the next review message and brief decision queue (not only logs), keeping other safe threads moving. Execute clear reversible user-directed changes as `user-directed` in `PLAN.md` with risk/revisit condition; pause irreversible, costly, or goal-breaking changes and ask. Never silently obey, ignore, delete evidence, or quietly revert.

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
| "Any question needs `ACTION NEEDED`/blocked record." | Content decisions go in the brief queue; keep safe work moving. |
| "I'll ask the user to review all items." | Report routine items; surface only blocking decisions with recommendation + default. |
| "Rewrite the old report for the new direction." | Frozen history stays untouched; supersede through living docs + a new packet. |

## Red flags — stop and fix

- Brief disagrees with `PLAN.md`/`PROGRESS.md`, or stale note/iteration treated as current.
- Feedback cleared without archived verbatim copy, or processed feedback left only in the inbox.
- No frozen `REPORT.md`, or a frozen packet/old report was rewritten.
- Hedged/ambiguous feedback recorded as a decision, or silence treated as approval.
- `USER_GUIDANCE.md` silently rewritten/deleted, or guidance/plan/evidence conflicts hidden.
- Irreversible action/evidence deletion without concern/queuing, or untracked/uncommitted files treated as recoverable.
- `.task/`/living docs inside a worktree; owner wrote a worker journal or worker edited shared docs.
- Abandoned exploration deleted before recording reason/evidence pointers.
- Review dumps raw logs or asks approval for routine work; safe work stalled on reversible defaults while user is away; silence treated as approval of goals.
