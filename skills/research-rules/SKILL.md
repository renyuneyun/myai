---
name: research-rules
description: Use when researching, exploring, searching for, or fetching online information — web pages, docs, PDFs, forum/issue threads, vendor specs — to answer a question, verify a claim, or produce a report, and before writing down any web-sourced conclusion or figure.
---

# Research Rules

## Overview

**Core principle:** a conclusion is only as strong as the source you can hand over. Save sources locally **as you go**; never reconstruct them later. Every conclusion must trace to a saved file plus the URL and time you saw it.

## When to Use

- Any task that finds, verifies, or synthesizes online information.
- **Symptom you are about to violate this:** you are about to write a report or answer containing a figure/claim, with no local copy of the page that proves it.

Not for: pure local codebase exploration, or throwaway lookups you will never cite.

## Task record

**REQUIRED SUB-SKILL:** use **task-record** for planning, progress, and resume — its `PLAN.md`, `PROGRESS.md`, and the cold-start protocol. This skill adds evidence rules on top and does not restate them. Below, `<record-dir>` means the task's record directory relative to the record root that `task-record` defines (the owning repo's main checkout when one repository inside the workspace owns the task; otherwise the workspace root): `.task/` for the default record, or `.task/<slug>/` when the task has its own record. (If `task-record` is unavailable, apply its rules directly: keep `PLAN.md` and `PROGRESS.md` in the record directory and update the state block as you go.)

## Outputs — shared, conventional names

All under `<record-dir>` (the record's own directory):

| Path | Purpose |
|------|---------|
| `<record-dir>/PLAN.md` | agenda: questions, approach, scope (owned by task-record) |
| `<record-dir>/PROGRESS.md` | running log; makes the task resumable (owned by task-record) |
| `<record-dir>/sources/<slug>/original.<ext>` | raw page exactly as served (`.html`/`.pdf`/`.json`) |
| `<record-dir>/sources/<slug>/<slug>.md` | clean markdown derivative |
| `<record-dir>/sources/INDEX.md` | source ↔ URL ↔ conclusion |

The owner writes the shared source tree and `sources/INDEX.md`. A dispatched research worker uses the worker-owned directory `<record-dir>/sources/<agent-id>/` with the same `<slug>/...` layout, keeps its own index there, and reports it in its journal; the owner promotes the entries into the shared `sources/INDEX.md` without editing or deleting the worker-owned directory. A worker never edits the shared index or another worker's directory.

## Rules

1. **Capture every supporting source.** Save every page that *directly* supports a conclusion, plus relevant upstream pages (the hop that led you there) when they carry evidence. Skip pure search-result/aggregator pages. If a page is paywalled or unusable, log it in the index — **never silently drop it**.
2. **Raw + clean, both.** For each source store the raw artifact as served (`original.html`) **and** a clean derivative (`<slug>.md`). Best effort — but the *real* best effort, not "I cited the URL". If a clean conversion genuinely fails, say so in the index.
3. **Two timestamps, distinct meanings.** (a) **visit time** = now, when you fetched it; (b) the **resource's own time** = its publication or last-updated date, which may be years older. Never conflate them. Format is task-record's: ISO-8601 with time and offset; a bare date is not a timestamp.
4. **Maintain the source index continuously.** The owner maintains `<record-dir>/sources/INDEX.md`; a research worker maintains its worker-local index under `<record-dir>/sources/<agent-id>/INDEX.md` and reports it in its journal for the owner to promote. For each source: URL, both times, and the conclusion it supports. Task state and progress go in `PROGRESS.md`, not here.
5. **Isolate tooling.** **REQUIRED SUB-SKILL:** use **env-isolation** for anything you install. Install into a workspace-local environment; never install globally. (If `env-isolation` is unavailable, follow that principle directly.)

## Converting pages

- **Discover an appropriate tool**, then prefer an installed skill or MCP over ad-hoc commands. Check your available skills, MCP servers, and CLIs for one that fits the source format. The following are *examples, not the only options*:
  - `baoyu-url-to-markdown` — interactive / JS-rendered HTML (requires `bun`).
  - the `pdf` skill — PDFs (`pdftotext`, `pdfplumber`).
- Raw bytes: `curl` or `webfetch`.
- If a required tool is missing, install it workspace-locally — see the **env-isolation** skill.

## Red Flags — stop and comply

- "The URL in my report is enough." → URLs rot and change; the saved bytes are the evidence. If you cite it, save it.
- "I'll save everything at the end." → interruptions are exactly why you save as you go.
- "Saving is overkill for a quick lookup." → if you will cite it, save it.
- "It was only a search-result page." → fine, but the page you clicked *through* is a source.
- A finished report with no record `sources/` directory, no `PROGRESS.md`, or no times on the sources.
