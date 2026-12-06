---
name: lecturer-feedback-whatsapp
description: Turn the daily feedback-form responses about one lecture or workshop into a detailed Hebrew WhatsApp message for the speaker (keep/improve by content category, per group, score ranges). Use when a course commander asks for feedback (פידבק / שימורים ושיפורים) to send to a speaker.
---

# Feedback to a speaker, as a WhatsApp message

Written during the 2026-11 cohort (feedback for Adiel and Ezran). The output is a message the course commander forwards to the speaker as is.

## 1. Find the data
- The daily Google Forms response sheets, one per group per day. Every sheet is listed in the cohort's `05-feedback/sources.md`; otherwise search Drive by the course name.
- Form titles can carry the wrong date: check the timestamps.
- Check which groups actually had the session. Some workshops run for one group only; say so in the message.
- Read with the Sheets `get_values` tool, not Drive `read_file_content`: the Drive read cuts long free text with "...".
- For each session the form has a "meaningful" score, a "contributed" score and keep/improve free text. Also scan "מה הדבר האחד מהיום שתיקח איתך מחר לצוות?" for answers that come from this session.

## 2. Analyse
- A lesson must recur (2+ respondents), as in the repo's rule 3. Write the count. A single comment goes under "הערות בודדות" and is never presented as a trend.
- Expansive, not summarised: keep the respondents' own wording in quotes (lightly cleaned), several quotes per theme. No trainee names.
- Count how many picked this session as their "one thing" and list examples. It's a strong keep signal.
- Complaints caused by the schedule (too late in the day, session cut short, too little time) are the staff's responsibility: write "זה עלינו ולא עליך" and what will change next time.

## 3. Scores
- Report "meaningful" and "contributed" separately (scale 1–7), per group.
- Context: the range across the course's lectures and workshops, per metric and per group. Compute it in code; never mix one metric's range with the other's.
- Lectures and workshops only. Leave out the opening talk, 360, the section-head panels, processing (עיבוד), the daily command corners and WLB.
- Don't state a rank ("X out of Y"). If the commander wants a phrase like "דורג באמצע", use it, but tell them privately when it's a stretch (e.g. around the 20th percentile).
- If one group scores everything lower, or the slot was late in the day, say so as context (e.g. the top session in group A also scored lower in group B).

## 4. Message format (Hebrew, ready to paste, inside a code block)
- Opening: "היי <name> 🙏 תודה רבה על ההרצאה בקורס רש"צים!" plus which forms and how many respondents.
- Legend: ✅ = שימור | 🔧 = שיפור
- Group the points by content category, not only keep/improve. Typical categories: הנושא והרלוונטיות, עומק התוכן ופתרונות, דוגמאות והמחשה, פרקטיות וכלים, העברה ומבנה, השפעה על המשתתפים, זמן וקצב, שיבוץ בלו"ז.
- When both groups had the session: one merged message, each point ending with its source in parentheses: (קב' א') / (קב' ב') / (קב' א' + קב' ב').
- WhatsApp formatting only: *bold*, • bullets, – sub-bullets. No tables, no markdown headers.
- End with *שורה תחתונה* (2–3 sentences: what landed, the main recurring improvement) and a warm thanks.
- Score context and other add-ons go as separate follow-up messages, when asked.

## 5. Optional follow-ups
- **"Which sessions did they love?"** The top 2–3 per group by score, what respondents liked (quotes), and the common thread set against this speaker's improve points (e.g. real data in front of the eyes, a tool or model to take home, a hands-on part, a clear structure). Also say what this speaker had that the others didn't.
- **The speaker's reply to the feedback:** record it in this repo. In `05-feedback/staff-notes.md` use a **[Name]** label for the speaker's words and **[Inferred]** for Claude's link to the records; add a pointer from the theme in `analysis.md`, and from the slot in `slot-decisions.md` if it's about timing. Branch and PR as in rule 8.

## Checks before sending
- Every number recomputed from the sheets; a count next to every theme.
- No single comment presented as a recurring lesson.
- No trainee names.
- Output: the WhatsApp text in a code block, plus at most 1–2 lines of notes to the commander outside it.
