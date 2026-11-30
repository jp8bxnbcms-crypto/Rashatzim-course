# Schedule

- **[slot-decisions.md](slot-decisions.md)** – what got in, what got out, what moved, and why. **Start here.**
- **[schedule-group-b.md](schedule-group-b.md)** / [.csv](schedule-group-b.csv) – group B's week, generated from the snapshot.
- **[snapshots/](snapshots/)** – the 'לוז משוער' sheet as of a date:
  - `_grid.csv` – both groups, merged cells filled in
  - `_grid-raw.json` – values and merges from the API
- **[prep-tasks.md](prep-tasks.md)** – the 'משימות' tab, through group B's lens.

## Adding a snapshot

```bash
python3 tools/grid_to_group.py 2026-11/02-schedule/snapshots/<date>_grid-raw.json B \
  2026-11/02-schedule/schedule-group-b.md 2026-11/02-schedule/schedule-group-b.csv \
  2026-11/02-schedule/snapshots/<date>_grid.csv
```

Commit each snapshot on its own, so `git diff` shows what moved.

## Version history of the control file

The Drive API returns only the latest revision, because the file belongs to Goni. The history before 30.11 was rebuilt from the planning conversations. To capture more: in the sheet, open File › Version history, export the versions that matter as CSV, and add each one as a dated snapshot.

## Not included on purpose

These tabs are left out because they hold personal data:
- 'חניכים' – names, absences
- 'רשימת מרצים אישורי כניסה'
