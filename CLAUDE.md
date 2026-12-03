# Working in this repo (for Claude and for people)

This is the knowledge base of the team-leads course (קורס רש"צים). It records what we taught, how the schedule was decided, and what trainees said, so the next course team starts from here. Read `README.md` and the cohort's `README.md` (e.g. `2026-11/README.md`) first.

## Who writes where

Each course commander documents **their own group**:
- **Group B (Miki & Raviv)** is already documented.
- **Group A (Shir & Karvitz)** adds files with a `group-a` suffix next to the group B ones:
  - `02-schedule/schedule-group-a.md`, generated with `tools/grid_to_group.py <raw.json> A ...`
  - `05-feedback/analysis-group-a.md`
  - `05-feedback/raw/<date>_group-a_scores.csv`
- **Staff notes:** add your own section to `05-feedback/staff-notes.md`, headed `## Day N – <date> (<name>)`. Don't edit another commander's notes.
- **Shared files** (`slot-decisions.md`, `goals.md`, `principles.md`, `content-pool.md`): add to them, and mark which group a point is about when it isn't both.

## Rules

1. **Links, not files.** Decks and lesson plans stay in Drive; the repo links to them from `03-sessions/README.md`.
2. **No personal data.** No trainee names, absences, personal numbers, or 360 answers. Feedback goes in as numeric scores (no timestamps) plus analysis: keep/improve themes with counts. Free text stays in the source form sheets; every sheet is listed in the cohort's `05-feedback/sources.md`. With Drive access, open the sheets for the original wording.
3. **A lesson must recur.** Only themes raised by 2+ respondents, or a trend across days, count as lessons; write the count next to each one. A single comment goes under "Single mentions (not lessons)".
4. **Staff notes are separate from trainee feedback.** They're the commander's judgment and aren't held to rule 3. Say so when trainee feedback points the same way.
5. **Every move needs a reason.** In `slot-decisions.md`, tag each change *stated* (someone said why), *constraint* (forced by a rule or a locked slot), or ❓ (reason unknown; ask the commander and fill it in).
6. **Schedule snapshots:** export 'לוז משוער' (values plus merges) to `02-schedule/snapshots/<date>_grid-raw.json`, run `tools/grid_to_group.py`, and commit each snapshot on its own.
7. **English in the repo.** Keep Hebrew only for names, quotes, and sheet or tab titles.
8. **One branch and PR per day or topic.** Use a merge commit (not squash), so the dated history stays. Several days can share one PR when they're written up together; then split the commits by topic (feedback, staff notes, schedule, process).
9. **Label who said it.** In staff notes and retros, mark each point:
   - **[Name]** – the commander said it.
   - **[Inferred]** – Claude's reading of their words or of the records.
   - **💡 [Claude]** – Claude's own suggestion, not yet discussed by the staff.

   Never present a Claude suggestion as a staff decision.

## Daily routine during the course

At the end of each day, or the next morning:
1. Get the day's feedback sheet link.
2. Add scores and analysis per rule 3.
3. Add the commander's staff notes.
4. If the schedule changed, take a new snapshot and update `slot-decisions.md`.
5. Add material links to `03-sessions/README.md`.
6. Open a PR.

## Access

The repo is private. Ask Miki to add your GitHub user as a collaborator. If you work through Claude, connect Claude to GitHub, then give it this repo: `jp8bxnbcms-crypto/Rashatzim-course`.
