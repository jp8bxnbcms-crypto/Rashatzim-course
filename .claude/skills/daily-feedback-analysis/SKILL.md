---
name: daily-feedback-analysis
description: Turn a course day's feedback-form responses into the repo's scores CSV and keep/improve analysis (the daily routine in CLAUDE.md). Use at the end of each course day or the next morning, when a commander gives the day's response sheet.
---

# Daily feedback analysis

The daily routine from `CLAUDE.md`, steps 1–2. One run per group per day.

## Input
- The day's Google Forms response sheet for the group. If no link is given, search Drive by the course name and the day.
- Check the timestamps: form titles can carry the wrong date.

## Steps
1. **Read** the whole sheet with the Sheets `get_values` tool (not Drive `read_file_content`, which cuts long text with "...").
2. **Scores CSV** → `<cohort>/05-feedback/raw/<YYYY-MM-DD>_group-<a|b>_scores.csv`
   - Columns: `respondent` (1..n), `comfort_sharing`, `clarity_link_to_goals`, then `<session>_meaningful`, `<session>_contributed` per session, in English snake_case (see the existing CSVs).
   - Numbers only. "לא רלוונטי" → empty. No timestamps, no free text (rule 2).
3. **Analysis** → a new `## Day N – <day> <date> ([responses](<sheet link>), n=<n>)` section in `analysis.md` (group B) or `analysis-group-a.md` (group A). Follow the existing sections:
   - **Scores (meaningful / contributed):** sessions ranked, mean to 2 decimals, n where it differs. One line of context where it matters (outlier respondent, people absent).
   - **Day-level:** comfort sharing and clarity of the link to course goals.
   - **Recurring themes (2+ respondents):** Keep / Improve, the count in parentheses, short translated quotes.
   - **Topics trainees want more of** (2+).
   - **One thing I'm taking to my team tomorrow:** grouped, with counts, and which session it came from.
   - **Single mentions (not lessons).**
4. **Sources:** add the sheet to `05-feedback/sources.md` with n.
5. **Cross-day:** if a theme recurs across days (e.g. "too late in the day"), say so; that's a trend even with one respondent per day.
6. **Branch and PR** for the day (rule 8). Staff notes are a separate step (`staff-notes.md`, labels per rule 9).

## Rules that bite
- Recompute every number in code, never by eye.
- A theme needs 2+ respondents. Write the count. One comment = single mention, however good.
- No trainee names, no section or soldier names, no comment that identifies its author.
- English in the repo; Hebrew only for quotes, names and sheet titles.
