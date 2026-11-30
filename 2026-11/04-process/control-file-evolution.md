# How the control file evolved

The control file is "קובץ שליטה - קורס רשצים נובמבר 2026" (Google Sheets, owned by Goni, created 27.10). Its structure changed as the planning matured. This page traces it from the first tabs to the current layout.

## 10.11 – starting point

Four tabs:
- **תכנים (content)** – 36 topics with columns for explanation, past feedback, owner and group size. Mostly empty: no owners, and 13 topics without an explanation.
- **מטרות (goals)** – empty.
- **חניכים (trainees)** – the roster was filled in that day: 29 trainees across 2 groups.
- **מנהלות (admin)** – logistics tasks.

The course calendar was built alongside the file: daily recurring blocks for gathering, opening, lunch and summary.

## 19.11 – goals become the planning backbone

- **מטרות** filled in: every content item mapped to a goal category, with owner and duration.
- **Status colours:** yellow = confirmed, light blue = undecided, white = unlikely.
- **New categories:** "won't be included", "classic frame", "other". See [goals](../01-design/goals.md#how-the-goals-were-shaped).

## 24.11 – from what to when and who

- **לוז משוער (draft schedule)** – built in the morning as a 15-minute grid. In the evening it was split into two columns per day (group A / group B), with shared content spanning both. "- כולם" and "- בקבוצות" were removed from cell text, because the layout already shows it.
- **משימות תכנים (content tasks)** – added. One row per session per group, with owner, group, and four status columns: coordinate / prepare / QA / closed end-to-end. Dropdown statuses, plus saved filter views for each group. QA was later limited to external content only.
- **פערים (gaps)** – added for open questions, unclear owners and pending decisions (for example: red lines had no owner; Zisko vs Avishai).
- **Green text in the schedule = locked externally.**

## 29.11 – consolidation (from the 29.11 calendar conversation)

1. **פערים cleaned up.** Closed items were deleted, and red lines was assigned per group: B = Raviv, A = to be decided.
2. **פערים merged into מנהלות.** Each gap was reworded as a task under a "פערים" category, and the gaps tab was deleted. Miki then renamed מנהלות to **משימות**.
3. **Duplicates removed.** The tasks tab (ex-מנהלות, about 58 rows) and משימות תכנים overlapped. Rows for coordinating speakers and building content were already covered by משימות תכנים's "coordinate" and "prepare" columns, so they were deleted. Any detail that existed only in the admin row was moved first, such as owner (Goni) or notes ("4 slots of 30 min", "a game with AI, not just a bar"). The rule Miki set: content tasks live only in the content-task table.
4. **The two tabs were unified into one tab, משימות**, in three sections:
   - **content tasks** – kept in the משימות תכנים format: per session per group, four statuses
   - **משימות נוספות** – prep, logistics and gaps, with owner, deadline and done
   - **דילמות להכרעה** – the open decisions, with owner, deadline and outcome
5. **Schedule ↔ calendar sync.** Everything green in the sheet became a calendar invite. Colours: shared = Sage, frame = Peacock, group A = Banana, group B = Lavender. Single-group events got the "קב׳ א׳ |" or "קב׳ ב׳ |" prefix. The task "move the schedule into the calendar" was then deleted, since it was done.
6. **"Coordinate" statuses** in משימות were updated from the green slots.

## Current tabs (30.11)

1. תכנים
2. מטרות
3. חניכים
4. גיליון4
5. משימות
6. לוז משוער
7. רשימת מרצים אישורי כניסה

## What to reuse next time

- **Start from the final layout:** content pool → goals map → schedule grid split per group → a single tasks tab (sessions, other tasks, dilemmas).
- **Keep one tasks tab.** Separate gaps and admin tabs went stale and were merged within a week.
- **Decide "locked = green + calendar invite" on day one.**

Source: the planning conversations, especially 24.11 "Draft schedule" and 29.11 "Course calendar". The Drive version history only exposes the latest revision to a non-owner.
