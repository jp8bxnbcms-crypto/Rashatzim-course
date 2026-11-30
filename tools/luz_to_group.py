import json, csv, sys
d = json.load(open(sys.argv[1]))
V, M = d["values"], d["merges"]
R, C = len(V), 13
g = [[(V[r][c] if c < len(V[r]) else "") for c in range(C)] for r in range(R)]
owner = {}
for r0, r1, c0, c1 in M:
    for r in range(r0, r1):
        for c in range(c0, c1):
            owner[(r, c)] = (r0, r1, c0, c1)

# full grid with merged cells filled
full = [row[:11] for row in g]
for (r, c), (r0, r1, c0, c1) in owner.items():
    if c < 11:
        full[r][c] = g[r0][c0]
with open(sys.argv[2], "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(full)

def t(r):
    if r >= 43: return "ערב"
    m = 9 * 60 + (r - 2) * 15
    return f"{m // 60:02d}:{m % 60:02d}"

days = ["ראשון 29.11", "שני 30.11", "שלישי 1.12", "רביעי 2.12", "חמישי 3.12"]
out = ["# לו\"ז קבוצה ב' (נגזר מ'לוז משוער')", "",
       "סימון: **[משותף]** = שתי הקבוצות יחד, **[ב']** = קבוצה ב' בלבד. זמן הסיום הוא תחילת המשבצת הבאה בגריד.", ""]
rows = []
for i, day in enumerate(days):
    cb = 2 + 2 * i
    out += [f"## {day}", ""]
    seen = set()
    for r in range(2, R):
        o = owner.get((r, cb), (r, r + 1, cb, cb + 1))
        if o in seen: continue
        r0, r1, c0, c1 = o
        txt = g[r0][c0].strip()
        if not txt: continue
        seen.add(o)
        shared = c0 <= cb - 1 and c1 > cb
        name, *who = txt.split("\n")
        tag = "משותף" if shared else "ב'"
        end = t(r1) if r0 < 43 else ""
        who_s = " / ".join(w for w in who if w and w != "—")
        out.append(f"- {t(r0)}–{end} **[{tag}]** {name}" + (f" — {who_s}" if who_s else ""))
        rows.append([day, t(r0), end, tag, name, who_s])
    out.append("")
open(sys.argv[3], "w", encoding="utf-8").write("\n".join(out))
with open(sys.argv[4], "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["יום", "התחלה", "סיום", "קבוצה", "מפגש", "מנחה"]); w.writerows(rows)
