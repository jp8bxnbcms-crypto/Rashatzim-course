---
name: cohort-kickoff
description: Start a new team-leads course cohort from the previous one - read its feedback, staff notes and schedule decisions, write the new cohort's previous-cohort-input.md, and set up the cohort folder. Use when planning of a new course begins.
---

# Starting a new cohort

The next course team should start from the last cohort's lessons, not from zero.

## Read (previous cohort)
- `05-feedback/analysis.md`, `analysis-group-a.md`, `comparison-a-vs-b.md`: per-session scores, recurring themes, cross-day ranking and trends.
- `05-feedback/staff-notes.md`: the commanders' own lessons (keep the labels; a 💡 [Claude] suggestion is not a decision).
- `05-feedback/next-time.md` if it was written.
- `02-schedule/slot-decisions.md` and `balance.md`: what moved and why, the general lessons at the end (e.g. late external locks displace internal content; workshops split, talks don't), talk vs interactive balance.
- `04-process/retro-*.md`, `01-design/goals.md`, `principles.md`, `content-pool.md`.

## Write
1. **New folder** `<YYYY-MM>/` with the same layout (`01-design` … `05-feedback`), each with a short README. Add the cohort to the root `README.md`.
2. **`01-design/previous-cohort-input.md`**, grouped as:
   - **Keep** – sessions in the top of the ranking, with scores and the reason trainees gave.
   - **Fix** – sessions worth keeping with a specific change (format, length, slot, speaker brief).
   - **Drop or rethink** – bottom of the ranking with a recurring reason.
   - **Missing** – topics trainees asked for on several days (e.g. project management, getting partners on board).
   - **Schedule lessons** – timing, the 2-hour rule, heavy days, processing on the same day vs the next day.
   - **Process lessons** – what to lock early, which speakers need briefing, form changes.
   Each point links to the line it came from and keeps its count. Staff opinion and trainee feedback stay labelled separately.
3. **`01-design/content-pool.md`** for the new cohort: carry over the pool with each item's previous score and verdict.
4. Copy `templates/daily-survey.md` into `05-feedback/survey-template.md`, updated for the planned sessions.
5. Branch and PR.

## Rules
- Only recurring themes become lessons (rule 3).
- Don't copy free text or names from the sheets.
- Ask the new commanders what they want to change before turning the input into a schedule.
