"""Talk vs interactive vs break balance for a group schedule CSV (output of grid_to_group.py).

Usage: python3 tools/balance.py <schedule.csv> > balance-section.md
Categories are by session title (English names from grid_to_group.py); edit KIND to reclassify.
"""
import csv, sys
from collections import OrderedDict

KIND = [  # (substring, kind) first match wins
    ("Lunch + AI practice", "practice+lunch"), ("Lunch", "break"), ("Break", "break"),
    ("Day opening", "frame"), ("Day summary", "frame"),
    ("processing", "interactive"), ("buffer", "interactive"), ("practice", "interactive"),
    ("command corner", "interactive"), ("Mentoring", "interactive"), ("workshop", "interactive"),
    ("The Clock", "interactive"), ("Bridge to reality", "interactive"), ("Course summary", "interactive"),
    ('The "I"', "interactive"), ("Team-building", "evening"),
]
def kind(name):
    for s, k in KIND:
        if s.lower() in name.lower(): return k
    return "talk"
mins = lambda t: int(t[:2]) * 60 + int(t[3:])

days = OrderedDict()
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8")):
    if not r["end"] or "NOT happening" in r["who"]: continue
    days.setdefault(r["day"], []).append((mins(r["start"]), mins(r["end"]), kind(r["session"]), r["session"]))

tot = {}
print("| | talk | interactive | practice over lunch | breaks+lunch | frame | longest run without a break |")
print("|---|---|---|---|---|---|---|")
for d, rows in days.items():
    acc, run, best, prev_end = {}, 0, (0, ""), None
    for s, e, k, n in sorted(rows):
        acc[k] = acc.get(k, 0) + (e - s)
        tot[k] = tot.get(k, 0) + (e - s)
        if k == "break" or (prev_end is not None and s > prev_end):
            run = 0
        if k != "break":
            run += e - s
            if run > best[0]: best = (run, f"until {e // 60:02d}:{e % 60:02d}")
        prev_end = e
    f = lambda k: f"{acc.get(k, 0) // 60}h{acc.get(k, 0) % 60:02d}"
    flag = " ⚠️" if best[0] > 120 else ""
    print(f"| {d} | {f('talk')} | {f('interactive')} | {f('practice+lunch')} | {f('break')} | {f('frame')} | {best[0]} min {best[1]}{flag} |")
t = lambda k: f"{tot.get(k, 0) // 60}h{tot.get(k, 0) % 60:02d}"
print(f"| **week** | **{t('talk')}** | **{t('interactive')}** | **{t('practice+lunch')}** | **{t('break')}** | **{t('frame')}** | |")
