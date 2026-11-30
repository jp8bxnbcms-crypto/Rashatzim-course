"""Turn a raw snapshot of the 'לוז משוער' sheet into one group's schedule.

Usage:
  python3 tools/grid_to_group.py <raw.json> <group A|B> <out.md> <out.csv> [<full-grid.csv>]

raw.json = {"values": <Sheets values A1:O48>, "merges": [[r0, r1, c0, c1], ...]}
(Sheets API get_values + get_spreadsheet fields=sheets.merges, zero-based, end-exclusive.)
Layout: col 0 = time, then 2 cols per day (group A, group B); row 2 = 09:00, 15-min rows; row 43 = evening.
A merge spanning both group columns = shared session.
"""
import csv, json, sys

NAMES = {  # Hebrew cell title -> English; unknown titles pass through unchanged
    "שיחה עם AWS": "Talk with AWS (host)", "שיחת פתיחה": "Opening talk", "הפסקה": "Break",
    'ה"אני"': 'The "I" (ה"אני")', "הפסקת צהריים": "Lunch", "הפסקת צהריים (45 דק')": "Lunch (45 min)",
    "תפיסת תפקיד מ' הקורס": "Course commander's role concept", "הצגת שאלון 360": "360 questionnaire – intro",
    "עיבוד שאלון 360 עם המפקד": "360 questionnaire – processing with commander", "שאלון 360 - זמן באפר": "360 – buffer",
    "סיכום יום": "Day summary", "גנאולוגיית המרכז": "Center genealogy", 'שיחת רח"ט': "Branch head (רח\"ט) talk",
    "סדנת ניהול זמן - עזרן": "Time-management workshop (Ezran)", 'שיחת מפמ"ר': 'Chief officer (מפמ"ר) talk',
    "לקיחת חלק בשינוי / הובלת שינוי": "Taking part in / leading change", "WLB ואיזון (פינת פיקוד יומית)": "WLB & balance (daily command corner)",
    "פתיחת יום": "Day opening", "פתיחת יום (הכל בראש)": "Day opening", "יישור קו לקראת ימי AI": "Alignment before the AI days",
    'שיחת רמ"דים': 'Section heads (רמ"דים) talk', "חניכה ופיתוח חיילים (חלק 1)": "Mentoring & soldier development (part 1)",
    "חניכה ופיתוח חיילים (חלק 2)": "Mentoring & soldier development (part 2)", "הקווים האדומים (פינת פיקוד יומית)": "Red lines (daily command corner)",
    "הרצאה על postmortem": "Postmortem lecture", "עיבוד - postmortem (45 דק')": "Postmortem – processing (45 min)",
    "ערב גיבוש (אקסטרה, ~3 שעות)": "Team-building evening (extra, ~3h)", "עבודה עם 80 מבחוץ": "Working with 80 – from the outside",
    "הטמעת AI לפרודקטיביות הצוות (כולל הפסקה קלה)": "AI for team productivity (incl. short break)",
    "ארוחת צהריים + תרגול AI 1": "Lunch + AI practice 1", "איך אני מנהל יותר טוב עם AI": "Managing better with AI", "תרגול AI 2": "AI practice 2",
    "פיקוד בשוטף ששוטף (פינת פיקוד יומית)": "Commanding in the daily flood (daily command corner)",
    "עבודה עם 80 מבפנים": "Working with 80 – from the inside", "עבודה עם 80 - עיבוד (45 דק')": "Working with 80 – processing (45 min)",
    "ניהול בחוסר ודאות (פינת פיקוד יומית)": "Managing under uncertainty (daily command corner)", '"השעון"': '"The Clock"',
    "גשר למציאות": "Bridge to reality", "סיכום קורס": "Course summary", "איך הניהול שלי משתנה בגלל AI": "How AI changes my management",
}
WHO = {"סגל הקורס": "course staff", "סגל": "staff", "גוני": "Goni", "רביב": "Raviv", "מיקי": "Miki", "רביב (שוקי)": "Raviv (Shuki)",
       "קרביץ מול נוי": "Karvitz with Noy", "שירף": "Shir", "מיקי (קורן)": "Miki (Koren)", "קרביץ": "Karvitz",
       "נועם ליכטבלאו": "Noam Lichtblau", "מיקי (אבישי קיטרון)": "Miki (Avishai Kitron)", "מיקי (טומי)": "Miki (Tomi)",
       "מיקי (עדיאל כהן)": "Miki (Adiel Cohen)", "מיקי (איתי בר וירין)": "Miki (Itai Bar-Virin)",
       "(כרגע לא מתקיים)": "(currently NOT happening)", "כל סגל ממנה 2 גיבורים": "each staff picks 2 trainee leads"}
DAYS = ["Sun 29.11", "Mon 30.11", "Tue 1.12", "Wed 2.12", "Thu 3.12"]

def main(raw, group, out_md, out_csv, full_csv=None):
    d = json.load(open(raw, encoding="utf-8"))
    V, M = d["values"], d["merges"]
    R, C = len(V), 13
    g = [[(V[r][c] if c < len(V[r]) else "") for c in range(C)] for r in range(R)]
    owner = {(r, c): tuple(m) for m in M for r in range(m[0], m[1]) for c in range(m[2], m[3])}
    if full_csv:
        full = [row[:11] for row in g]
        for (r, c), (r0, _, c0, _) in owner.items():
            if c < 11: full[r][c] = g[r0][c0]
        csv.writer(open(full_csv, "w", newline="", encoding="utf-8")).writerows(full)
    t = lambda r: "evening" if r >= 43 else f"{(540 + (r - 2) * 15) // 60:02d}:{(540 + (r - 2) * 15) % 60:02d}"
    off = 1 if group == "A" else 2
    md = [f"# Group {group} schedule (as of snapshot)", "",
          "`[shared]` = both groups together, `[" + group + "]` = this group only. End time = start of the next grid slot.", ""]
    rows = []
    for i, day in enumerate(DAYS):
        cg, other = off + 2 * i, (2 if off == 1 else 1) + 2 * i
        md += [f"## {day}", ""]
        seen, last_end = set(), 2
        for r in range(2, R):
            o = owner.get((r, cg), (r, r + 1, cg, cg + 1))
            if o in seen: continue
            r0, r1, c0, c1 = o
            txt = g[r0][c0].strip()
            if not txt: continue
            seen.add(o)
            if r0 > last_end and r0 < 43:
                md.append(f"- {t(last_end)}–{t(r0)} *(empty in grid)*")
            last_end = max(last_end, r1)
            shared = min(c0, c1 - 1) <= min(cg, other) and c1 - 1 >= max(cg, other)
            name, *who = txt.split("\n")
            name = NAMES.get(name, name)
            who = " / ".join(WHO.get(w, w) for w in who if w and w != "—")
            tag = "shared" if shared else group
            end = t(r1) if r0 < 43 else ""
            md.append(f"- {t(r0)}–{end} `[{tag}]` {name}" + (f" — {who}" if who else ""))
            rows.append([day, t(r0), end, tag, name, who])
        md.append("")
    open(out_md, "w", encoding="utf-8").write("\n".join(md))
    w = csv.writer(open(out_csv, "w", newline="", encoding="utf-8"))
    w.writerow(["day", "start", "end", "audience", "session", "who"]); w.writerows(rows)

if __name__ == "__main__":
    main(*sys.argv[1:])
