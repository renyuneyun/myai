# Bootstrap and adoption

Read before creating a supervised-research program or adopting an existing project with another layout.

All living/frozen paths below live under `<record-dir>` (the `task-record` record directory `.task/` or `.task/<slug>/`), never at the workspace root.

## New program

1. Create the `task-record` record first (resolve its record root and add the short `AGENTS.md` pointer).
2. Seed `<record-dir>/PLAN.md` with the user's initial goals, scope, constraints, and decisions.
3. Create `<record-dir>/USER_GUIDANCE.md` from `user-guidance.md` with the user's stated goals/preferences/constraints; keep it user-owned and append-mostly.
4. Write `<record-dir>/RESEARCH_BRIEF.md` from the template in `file-formats.md`: status line, `Needs your attention` (or None), `FYI / proceeding on assumptions`, agreed goal, explicit working assumptions, current synthesis (may say "no findings yet"), and next step.
5. Create `<record-dir>/FEEDBACK_INBOX.md` with its header and an empty `## New feedback`; announce its exact path to the user (and point to `USER_GUIDANCE.md` as the durable user-owned file).
6. Create `<record-dir>/EXPLORATIONS.md` if work branches or explorations are already planned; otherwise create it when the first parallel/abandoned exploration appears.
7. Start at `<record-dir>/iterations/001-...`.

## Migration rule: one canonical copy

Never keep two full live copies of the same content. For each legacy file, choose one disposition and record it in the adoption map (saved in iteration 001 `REPORT.md` and linked from `<record-dir>/NOTES.md` Access and/or `PLAN.md` Decisions):

- **Keep in place as canonical or evidence:** leave the file at its original path and point to it (path/anchor) from living docs without copying its body. Good for large artifacts/data, user-owned files the user wants kept where they are, and existing sources.
- **Move/rename:** move the file into its canonical location when its role maps clearly and moving is safe (`git mv`/move). Record old→new in the adoption map/`PLAN.md`. If external links still use the old path, leave at most a one-line pointer stub there — never a full copy.
- **Freeze/archive once:** for obsolete, superseded, or mixed legacy files, move the original once to frozen historical evidence (for example `<record-dir>/iterations/001-.../legacy/` or task-record `archive/`) or leave it in place as historical evidence; extract only what is needed into living files with pointers. Do not rewrite old content.
- Pointers and short synthesized summaries are fine; copying a full legacy document into a second canonical file is not. If a mix of roles exists, split content into canonical targets and keep one raw source copy as historical evidence.

### Mapping by legacy content type

| Legacy content | Target / disposition |
|---|---|
| User goals, preferences, constraints, standing instructions | `<record-dir>/USER_GUIDANCE.md`; move the user-owned file there if safe, or keep it in place as the single authoritative file linked from `USER_GUIDANCE.md`; never duplicate full text |
| Current synthesis, brief, or findings summary | `<record-dir>/RESEARCH_BRIEF.md`; move/synthesize; detailed findings remain linked evidence |
| Plan, status, progress, old task records | task-record `<record-dir>/PLAN.md`, `PROGRESS.md`; migrate/merge per `task-record`; old live copy becomes a pointer or frozen history |
| Pending/active user feedback or comments | archive verbatim once in `<record-dir>/iterations/001-.../feedback.md` (move/freeze the legacy source once), then create empty `<record-dir>/FEEDBACK_INBOX.md` and announce the switch |
| Experiments, code, data | leave in place; register in `<record-dir>/EXPLORATIONS.md` with paths/status/evidence; do not copy artifacts |
| Literature/sources | `research-rules` `<record-dir>/sources/` + `INDEX.md`; move sources into the layout or cite external paths in the index without copying raw files |
| Historical reports, notes, logs | freeze as historical evidence in place or move once to `iterations/`/`archive/`; point from living docs/NOTES; never copy into living files |
| Existing task-record/AGENTS pointer | migrate per `task-record` first (record root, format, merge old/new) |

## After adoption

- Treat adoption as iteration 001 (or a setup pass recorded there): its `REPORT.md` contains the adoption map plus gaps/assumptions/decisions needed; archive pending feedback, announce canonical paths (`USER_GUIDANCE.md`, `FEEDBACK_INBOX.md`), and record decisions with provenance.
- Check single-copy integrity: every legacy file has exactly one disposition in the adoption map, and no full legacy document is duplicated in living files.
- Resume the normal iteration protocol from living files + `USER_GUIDANCE.md` + task-record state. Legacy docs are evidence/history; files left in place as canonical/pointed sources are consulted via their links. Do not stall on perfect cleanup — pointer-based adoption can remain indefinitely; ask the user only before unrecoverable or ownership-ambiguous moves.
