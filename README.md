# Team leads course (קורס רש"צים) – knowledge base

What we taught, how the schedule was decided, and what trainees said, kept so the next course team starts from here instead of from zero.

## Cohorts

- **[2026-11](2026-11/)** – 29.11–3.12.2026, recorded from group B's point of view (Miki & Raviv)

## Layout per cohort

```
<YYYY-MM>/
├── 01-design/    goals, content pool, input from the previous cohort, working principles
├── 02-schedule/  slot decisions (what moved and why), talk/processing balance, dated snapshots, prep tasks
├── 03-sessions/  session list with links to the material
├── 04-process/   timeline, planning conversations
└── 05-feedback/  survey template, anonymised exports, analysis, keep/improve
```

- `templates/` – reusable forms
- `.claude/skills/` – Claude skills for running the course (picked up automatically when you work on this repo with Claude Code):
  - `lecturer-feedback-whatsapp` – feedback form responses → a WhatsApp message to a speaker
  - `daily-feedback-analysis` – the day's form → scores CSV + keep/improve analysis
  - `day-opening-brief` – today's feedback → tomorrow's skeleton, flags and day-opening points
  - `schedule-snapshot` – export the planning sheet → per-group schedules, balance, slot decisions
  - `schedule-to-calendar` – keep the sheet and the course calendar in sync (naming, colours, rules)
  - `speaker-brief` – a WhatsApp brief to a guest speaker before their session
  - `cohort-kickoff` – start a new cohort from the previous cohort's lessons
- `tools/` – scripts:
  - `grid_to_group.py` – turns a sheet snapshot into one group's schedule
  - `balance.py` – talk vs interactive vs break minutes

## Rules

- **Links, not files.** Decks and lesson plans stay in Drive; this repo links to them.
- **No personal data:** no trainee names, absences, personal numbers or 360 answers. Feedback goes in anonymised.
- **Keep this repo private.**
- **One commit per schedule snapshot**, dated to when it was taken, so `git log` is the timeline.
