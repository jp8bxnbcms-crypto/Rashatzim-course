---
name: schedule-snapshot
description: Export the 'לוז משוער' sheet, turn it into per-group schedules and the talk/interactive balance, commit it as a dated snapshot, and record what moved in slot-decisions.md. Use whenever the course schedule changed.
---

# Schedule snapshot

Rule 6 in `CLAUDE.md`. The planning sheet is the control file ("קובץ שליטה"), tab `לוז משוער`.

## Steps
1. **Export** the raw grid to `<cohort>/02-schedule/snapshots/<YYYY-MM-DD>_grid-raw.json`:
   - values: Sheets `get_values` on `'לוז משוער'!A1:O48`
   - merges: `get_spreadsheet` with `fields=["sheets.properties.title","sheets.merges"]`; keep the merges of this tab as `[r0, r1, c0, c1]`, zero-based, end-exclusive.
   - JSON: `{"values": [...], "merges": [[...], ...]}`
2. **Per group:**
   `python3 tools/grid_to_group.py <raw.json> B <cohort>/02-schedule/schedule-group-b.md <cohort>/02-schedule/schedule-group-b.csv <cohort>/02-schedule/snapshots/<date>_grid.csv`
   and the same with `A` and the `-group-a` files.
   - New Hebrew session titles or presenters show up untranslated: add them to `NAMES` / `WHO` in the script and re-run.
   - If the layout changed (days, rows, columns), fix the docstring assumptions first.
3. **Balance:** `python3 tools/balance.py <schedule.csv>` and update `balance.md`. Flag any run longer than 2 hours without a break (the course rule: never more than 2 hours of sessions without a break; add a 15-min break).
4. **Commit the snapshot on its own** (one commit per snapshot, dated), so `git log` is the timeline.
5. **slot-decisions.md:** for every session that moved, appeared or was dropped, add a line under its day: time, title, `[shared]` / `[A only]` / `[B only]`, what changed, and a tag:
   - *Stated* – someone said why (quote it),
   - *Constraint* – forced by a rule or a locked slot,
   - ❓ – reason unknown; list it and ask the commander.
   Diff against the previous snapshot's CSV to find the moves.
6. Separate commit for `slot-decisions.md`, then a PR.
