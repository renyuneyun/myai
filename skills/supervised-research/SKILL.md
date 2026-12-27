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

- **New program:** create the `task-record` record first; seed `PLAN.md` with initial goals/scope/decisions; write the first `RESEARCH_BRIEF.md` with goals and explicit assumptions; create `FEEDBACK_INBOX.md` (header + empty `## New feedback`) and announce its path; create `EXPLORATIONS.md` if work branches; start at iteration 001.
- **Existing program with another layout:** inspect existing goals, findings, feedback, and experiment docs first. Preserve legacy files in place and synthesize current truth into `RESEARCH_BRIEF.md`/`PLAN.md` with pointers to them; mark gaps as assumptions. If feedback already exists elsewhere, archive pending comments verbatim into iteration 001 before pointing the user to the canonical `FEEDBACK_INBOX.md`. Register existing explorations/worktrees in `EXPLORATIONS.md`; move a legacy file only when its role clearly maps to a living or frozen file, recording the move and a durable pointer in `PLAN.md`. Old-layout docs remain historical evidence unless promoted. If a task-record already exists, migrate it per `task-record` first.

## Record layout and authority

All paths are under `<record-dir>` (`.task/` or `.task/<slug>/`). Living files stay flat beside `PLAN.md`/`PROGRESS.md`:

| Path | Role |
|---|---|
| `PLAN.md` | task-record: authoritative goal, scope, decisions |
| `PROGRESS.md` | task-record: state, checklist, log |
| `NOTES.md` | task-record: reusable know-how |
| `RESEARCH_BRIEF.md` | living user-facing brief; must agree with `PLAN.md`/`PROGRESS.md` |
| `FEEDBACK_INBOX.md` | stable user write surface for pending feedback |
| `EXPLORATIONS.md` | living exploration register (when multiple/parallel or abandoned explorations exist) |
| `iterations/NNN-YYYY-MM-DD-<slug>/` | frozen `REPORT.md` + verbatim `feedback.md` |
| `explorations/<id>/` | optional per-exploration artifacts |
| `sources/`, `workers/`, `scripts/`, `archive/` | task-record / research-rules |

If `RESEARCH_BRIEF.md` conflicts with `PLAN.md`/`PROGRESS.md`, they win — fix the brief. Keep detail where it lives: current truth in the brief/plan, state/checklist in `PROGRESS.md`, evidence in `sources/`/`explorations/`, frozen summaries + dispositions in `iterations/`; link instead of duplicating. Iteration packets are concise deliverables that never replace task-record logs or `sources/`.

## Living file formats

**`RESEARCH_BRIEF.md`** — one-page target, updated every iteration:

```markdown
# Research brief — <program>
Updated: <timestamp>
Status: <one line>
## Agreed goal
## Working assumptions
- <explicit assumption> — why assumed; how to test/reverse
## Current synthesis / findings
- <finding with evidence link>
## Decisions needed from you
- <decision>: context; options; recommendation; safe default if user is silent
## Next step
## Pointers
```

**`FEEDBACK_INBOX.md`** — freeform user surface; announce this path in every review message. Intake: copy pending text **verbatim** to the iteration's `feedback.md` (channel/time), then reset the inbox to header + pointer + empty `## New feedback`. Archive first; re-read before clearing and preserve newly added lines. Record chat feedback likewise (verbatim or marked paraphrase + channel/time). Never delete unarchived text; pending text is not a decision.

**`EXPLORATIONS.md`** — created when multiple/parallel or abandoned explorations exist; one row per exploration: id, question/hypothesis, status, owner/worker, workspace (worktree path + branch + base commit, or artifact dir), latest evidence/decision pointer, last update. Statuses: `active` (worked now), `parallel` (intentionally kept alongside another line), `paused` (deferred by choice/user absence), `blocked` (waiting on external input/dependency), `concluded` (enough evidence/decision, success or negative), `abandoned` (stopped without conclusion: dead end, superseded, or user-directed).

**Iteration packets** — `iterations/NNN-YYYY-MM-DD-<slug>/REPORT.md` has the historical banner as its literal first line: `> HISTORICAL — NOT CURRENT. Current direction is in RESEARCH_BRIEF.md and PLAN.md.` Cover: feedback consumed (link `feedback.md`), goal snapshot, work done, findings/evidence links, decisions/assumptions, exploration changes, open decisions, next step. Record a **per-item disposition** for every consumed feedback item (e.g. applied, decision, assumption, queued, declined with reason, acknowledged) so nothing is silently dropped; keep routine detail brief and linked. `feedback.md` is the verbatim consumed feedback (note if none). One feedback-to-review cycle is one iteration; an autonomous continuation gets the next numbered packet labelled "no new user feedback" with its assumptions. Frozen packets are never rewritten.

## Iteration protocol

1. **Intake:** read living files; archive pending inbox/chat feedback verbatim into the iteration packet; triage directives, corrections, answers, questions/ideas, ambiguity. Feedback may arrive late or cite an older report — reconcile against current living state, not an old snapshot.
2. **Reconcile:** record explicit guidance in `PLAN.md` Decisions with time + source (`user-directed`, `evidence`); use `agent-assumption` only for a reversible operating choice made on agent judgment (e.g., a safe default). Silence is not approval: only explicit feedback changes agreed goals; uncommented areas keep prior goals while bounded aligned exploration continues. Hedged/ambiguous guidance stays a Working assumption in `RESEARCH_BRIEF.md`, not a decision. Newest explicit guidance wins; if feedback targets an older report or already-superseded instruction, note that and apply only what fits current state. Handle conflicts under Disagreement.
3. **Plan:** choose highest-value aligned work — user-commented items and bounded proactive exploration; write ahead in `PROGRESS.md`/`EXPLORATIONS.md`.
4. **Work:** use `research-rules` for online sources; follow task-record write-ahead/checkpoint rules; isolate explorations below.
5. **Synthesize:** update living files; freeze `REPORT.md`/`feedback.md`; send a concise review message (direction, delta, decisions needed with recommendation + safe default, next step, paths).
6. **Continue or wait:** continue aligned reversible work and renew the lease when continuing; if paused with no safe unblocked work, set `Lease-Expires: none` per task-record.

## Parallel explorations and worktrees

- The canonical record lives in the owning repository's **main checkout**; linked worktrees never own `.task/`, `RESEARCH_BRIEF.md`, `FEEDBACK_INBOX.md`, or iterations; the user uses only the canonical record.
- Code explorations use separate linked worktrees/branches, registered with path, branch, base commit, owner, status. Pure research artifacts go under `<record-dir>/explorations/<id>/` (or reserved worker output dir).
- Follow task-record's single-writer owner/worker protocol: owner alone edits shared docs; a dispatched worker gets a fresh id and append-only journal at `<record-dir>/workers/<agent-id>.md`, reads living docs read-only, writes only its journal + assigned worktree/output. The owner never writes a worker journal; if the owner does the work itself, do not fabricate one — use register/artifacts/log. Owner integrates code before docs.
- Outcomes: concluded → promote result to brief/plan/NOTES, mark concluded with evidence/commits; active/parallel → keep visible; paused/blocked → record what is awaited; abandoned → record reason, time, evidence/branch/artifact pointers. Before removing a worktree, record its branch, base, and latest commit in the register and preserve a recoverable branch/commit pointer; never silently delete an unrecorded exploration.
- Independent programs keep their own `.task/<slug>/` and never edit this program's files; keep the repo `AGENTS.md` pointer generic per task-record.

## Autonomy, review, and disagreement

- **Proceed without asking:** reversible, local, low/moderate-cost work aligned with the agreed goal — verification, analysis, drafts, isolated experiments, records, option briefs.
- **Pause that thread and queue a decision:** goal/scope change, irreversible/external/public actions (delete, publish, send, push, spend), high-cost/long-running work, conflict with explicit guidance/agreed goals, or user-reserved decisions. Keep other safe threads moving.
- Keep proactive exploration bounded and aligned; default to few active explorations; do not multiply threads without user appetite. Prefer a reversible assumption for ambiguous feedback; ask if interpretations diverge materially.
- **Limited review time:** default surface is `RESEARCH_BRIEF.md` + latest `REPORT.md` + concise chat summary; logs, journals, sources, experiments stay linked. Report routine work; do not ask approval for it. Batch only blocking/high-value decisions, each with recommendation + safe default (or state that the agent waits). Record content decisions in the brief's decision queue and `PROGRESS.md` State (`Blockers`/`Position`/`Next action` as appropriate); use task-record's `ACTION NEEDED`/read-only block for ownership/lease anomalies or explicit blocking escalation — do not freeze the whole record when one thread awaits a content decision.
- **User may be wrong / regressions:** preserve evidence; put the concern with evidence + recommendation in the next review message and `RESEARCH_BRIEF.md` decision queue (not only logs), keeping other safe threads moving. A clear reversible user-directed change is executed, marked `user-directed` in `PLAN.md` with risk/revisit condition, and superseded decision/evidence stays linked. If irreversible, costly, or breaking agreed goals/evidence, pause that thread and ask before acting. Surface later regressions proactively; never silently obey, ignore, delete evidence, or quietly revert.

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
| "Any question needs `ACTION NEEDED`/blocked record." | Content decisions go in the brief queue; keep safe work moving. |
| "I'll ask the user to review all items." | Report routine items; surface only blocking decisions with recommendation + default. |
| "Rewrite the old report for the new direction." | Frozen history stays untouched; supersede through living docs + a new packet. |

## Red flags — stop and fix

- Brief disagrees with `PLAN.md`/`PROGRESS.md`, or stale note/iteration treated as current.
- Feedback cleared without archived verbatim copy, or processed feedback left only in the inbox.
- No frozen `REPORT.md`, or a frozen packet/old report was rewritten.
- Hedged/ambiguous feedback recorded as a decision, or silence treated as approval.
- Irreversible action or evidence deletion from contradictory feedback without raising concern/queuing.
- `.task/`/living docs inside a worktree; owner wrote a worker journal or worker edited shared docs.
- Abandoned exploration deleted before recording reason/evidence pointers.
- Review dumps raw logs or asks approval for routine work; safe work stalled while user is away.
