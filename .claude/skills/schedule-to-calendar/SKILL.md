---
name: schedule-to-calendar
description: Keep the course Google Calendar in sync with the 'לוז משוער' sheet, using the course's event naming, description and colour rules. Use when sessions are added or moved, or when a commander asks to update the schedule in both places.
---

# Sheet ↔ course calendar

The sheet (`לוז משוער` in the control file) and the course Google Calendar must match. When a commander asks to move something, change **both**.

## Event rules
- **Calendar:** the course's own calendar (e.g. "קורס רש"צים 2026"), not anyone's personal one.
- **Title:** the session title as in the sheet cell, without the presenter.
- **Group-only events:** prefix `קב׳ א׳ | ` or `קב׳ ב׳ | `. Shared events have no prefix.
- **Description:** only `בהנחיית <presenter>`, where the presenter is the name in parentheses in the sheet cell. No description when there's no guest presenter (e.g. שיחת מפמ"ר, ערב גיבוש).
- **Colours:** shared sessions = Sage; admin (התכנסות, פתיחת יום, meals, breaks, סיכום יום) = Peacock; group A = Banana; group B = Lavender.
- When moving existing events, don't notify guests unless asked (`notificationLevel: NONE`).

## Scheduling rules to check on every change
- Never more than 2 hours of sessions without a break; insert a 15-min break when needed.
- A speaker who runs a session for both groups can't overlap with themselves. Leave at least 15 minutes between their two runs.
- Heavy talks late in the day score lower (2026-11: two sessions got "too late, hard to concentrate"). Prefer mornings for talks; put workshops and corners later.
- Workshops run per group; talks run in the plenary.
- Group-only gaps: if one group has an empty slot while the other has a session, say so and ask what goes there.

## Steps
1. Read the affected range of the sheet (`get_values`) and the calendar events for that day.
2. Propose the change when it has knock-on effects (shows the new order per group, with times). When the request is clear, just do it.
3. Update the sheet: cell values, merges (a merge across both group columns = shared session), background colours like the neighbouring cells.
4. Update or create the calendar events per the rules above.
5. Reply with the new order of the affected day, per group, and anything left empty.
6. If the change matters for next time, run the `schedule-snapshot` skill.
