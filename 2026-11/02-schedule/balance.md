# Balance: talks vs interaction vs breaks (group B)

Generated with `python3 tools/balance.py 2026-11/02-schedule/schedule-group-b.csv` from the 30.11 snapshot.

How sessions are classified:
- **talk** – frontal lectures and talks.
- **interactive** – workshops, processing, command corners, mentoring stations, The "I", "The Clock", bridge to reality, course summary.
- **frame** – day opening and day summary.

To change a classification, edit `KIND` in the script. The "longest run" column checks the two-hour rule.

| | talk | interactive | practice over lunch | breaks+lunch | frame | longest run without a break |
|---|---|---|---|---|---|---|
| Sun 29.11 | 3h00 | 3h30 | 0h00 | 2h00 | 0h30 | 120 min until 12:30 |
| Mon 30.11 | 4h45 | 2h15 | 0h00 | 2h00 | 0h30 | 90 min until 12:45 |
| Tue 1.12 | 2h45 | 3h15 | 0h00 | 1h45 | 0h45 | 135 min until 18:15 ⚠️ |
| Wed 2.12 | 3h00 | 2h30 | 1h30 | 2h00 | 0h45 | 195 min until 15:00 ⚠️ |
| Thu 3.12 | 0h00 | 4h15 | 0h00 | 1h30 | 0h45 | 120 min until 16:30 |
| **week** | **13h30** | **15h45** | **1h30** | **9h15** | **3h15** | |

## Reading it

- **Overall split:** 13.5h of talks against about 15.75h of interactive time, plus 1.5h of AI practice over lunch. That's close to 1:1.
- **Monday is the talk-heavy day:** 4h45 of talks, mostly locked external speakers (Shuki, branch head, chief officer, Koren). Only Ezran's workshop and WLB are interactive.
- **Thursday is all interactive:** no talks at all, all reflection and closure.
- **Talks that got processing right after:** 360 (with commander), postmortem (45 min split), Working with 80 (45 min split, one session for both talks).
- **Talks with no processing:** Shuki, branch head, chief officer, Koren. The section heads talk is listed as a talk here, but it actually runs as small-group stations.
- **Two-hour rule:**
  - **Wed:** 10:15–15:00 is Tomi's block. "Lunch + practice" is counted as content, so this is a judgment call.
  - **Tue:** postmortem, then processing, then day summary, with no break from 16:00.
- **Mondays and Wednesdays end late** (18:30 / 18:45). Tuesday then continues into the team-building evening.

The real test is the feedback. Check whether the talk-heavy Monday scored lower on "meaningful" than the interactive days.
