# -*- coding: utf-8 -*-
"""F05 · קבצים בינאריים: רשומות עם fwrite ו-fread — video script (build: tools/video/vid.py F05).

Source: courses/files_strings/C05.js (lesson + goal). Exam anchor: 20B-B-Q4d (a binary file opened in a text editor:
integers look like gibberish, characters are readable; key b), not a level/boss quiz id.
The plan's anchor 22B-A-Q3 (appropriateAppartment) was dropped on purpose: C05-Q5 (find the bug in a count of
apartments by rooms and max price) is its content twin, and solving it would show that quiz item's answer (&&).
Avoided on purpose: every C05 quiz case (which fwrite line writes a whole rec; the scores 50 90 70 95 60 >= 70; the
third fread on a 2-record file; the file sizes of 7 vs 1234567; the apartments; the order of the id-printing function).
Worked example with new data: a new struct reading {day, temp}, three records written with one fwrite and read back
with fread(...) == 1, filtered by temp >= 25 (prints 2 3).
Every value is computed in Python and checked by running the C on real files with clang when it is here.
"""
import struct

from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_files_strings as fs
from w_code import cc

# ---------------------------------------------------------------- data (verified)
RECS = [(1, 18), (2, 27), (3, 25)]
HOT = [d for d, t in RECS if t >= 25]
SIZE = 8
BIN = b"".join(struct.pack("<ii", *r) for r in RECS)
assert HOT == [2, 3] and len(BIN) == 3 * SIZE
PRE = "typedef struct\n{\n    int day;\n    int temp;\n} reading;\n"
out, files = fs.run({}, '    reading r[3] = {{1, 18}, {2, 27}, {3, 25}}, a; int n = 0;\n'
                        '    FILE *f = fopen("temps.bin", "wb"); fwrite(r, sizeof(reading), 3, f); fclose(f);\n'
                        '    f = fopen("temps.bin", "rb");\n'
                        '    while (fread(&a, sizeof(a), 1, f) == 1) { n++; if (a.temp >= 25) printf("%d ", a.day); }\n'
                        '    printf("| %d %d %d", n, (int)fread(&a, sizeof(a), 1, f), (int)sizeof(reading)); fclose(f);',
                    pre=PRE, out_names=["temps.bin"])
assert out is None or (out == "2 3 | 3 0 8" and files["temps.bin"] == BIN)

# exam 20B-B-Q4d: an int and two chars written in binary
N = 1000
BYTES = struct.pack("<i", N) + b"Hi"
assert BYTES.hex(" ").upper().split() == ["E8", "03", "00", "00", "48", "69"]
out, files = fs.run({}, '    int n = 1000; FILE *f = fopen("x.bin", "wb");\n'
                        '    fwrite(&n, sizeof(n), 1, f); fwrite("Hi", 1, 2, f); fclose(f);', out_names=["x.bin"])
assert files is None or files["x.bin"] == BYTES
HEX = [f"{b:02X}" for b in BYTES]
SEEN = ["è", "♥", "·", "·", "H", "i"]          # what an editor shows: two unrelated symbols, two blanks, then Hi
assert [chr(b) for b in BYTES[4:]] == ["H", "i"] and "1000" not in BYTES.decode("latin-1")
Q = BANK["20B-B-Q4d"]
assert Q["correctId"] == "b"
OPTS = [(o["id"], o["value"]) for o in Q["options"]]
assert OPTS[1][1].startswith("מספרים שלמים לא ניתנים לקריאה")

# ---------------------------------------------------------------- stage pieces
WRITE = """reading r[3] = {{1, 18}, {2, 27}, {3, 25}};
FILE *f = fopen("temps.bin", "wb");
if (f == NULL)
    return 1;
fwrite(r, sizeof(reading), 3, f);
fclose(f);"""
READ = """reading a;
while (fread(&a, sizeof(a), 1, f) == 1)
    if (a.temp >= 25)
        printf("%d ", a.day);"""
OFFS = [0, 8, 16, 24]

FWRITE, FREAD, SIZEOF, RB, WB = "אֶף רַייט", "אֶף רִיד", "סַייז אוֹף", "אָר בִּי", "דַאבֶּל יוּ בִּי"
READING, TEMP, DAY = "רִידִינְג", "טֶמְפּ", "דֵּיי"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעבור לקבצים בינאריים: נכתוב רשומות לקובץ, נקרא אותן בחזרה בלולאה, ונסנן לפי תנאי."),
    P("ובסוף נפתור סעיף ממבחן: מה רואה מי שפותח קובץ בינארי בעורך טקסט.", hold=0.4),
], stage='<div class="kicker">F05 · קבצים ומחרוזות</div><h1>קבצים בינאריים: fwrite ו-fread</h1>'
         '<p>לכתוב רשומות לקובץ בינארי, לקרוא אותן בלולאה ולסנן לפי תנאי.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("בקובץ טקסט שומרים תווים: המספר עשרים ושבע נשמר כשתי ספרות, שני תווים.", do=show("i-c1")),
    P("בקובץ בינארי שומרים את הבתים עצמם, בדיוק כמו שהם בזיכרון. בלי להמיר לספרות.", do=show("i-c2")),
    P("לכן כל רשומה תופסת אותו מספר בתים, רשומה אחרי רשומה, בלי רווחים ובלי שורות.", do=show("i-c3")),
    P(f"ופותחים עם האות {cc('b')}: {cc('wb')} לכתיבה, ו-{cc('rb')} לקריאה.",
      say=f"ופותחים עם האות בִּי: {WB} לכתיבה, ו{RB} לקריאה.", do=show("i-c4")),
    P(f"נשתמש במבנה חדש: מדידה של טמפרטורה. מספר היום, והטמפרטורה שנמדדה בו.",
      do=show("i-code"), hold=0.3),
], stage=wc.code("i-code", PRE, size=40).replace('class="code ', 'class="code h '),
   panel=st.card("i-c1", "plain", f"טקסט: {cc('27')} ← שני תווים")
         + st.card("i-c2", "plain", "בינארי: הבתים של המשתנה, כמו בזיכרון")
         + st.card("i-c3", "ex", "כל הרשומות באותו גודל, צמודות")
         + st.card("i-c4", "rule", f"🔑 {cc(chr(34) + 'wb' + chr(34))} · {cc(chr(34) + 'rb' + chr(34))}"))

write = Scene("write", "כתיבה עם fwrite", [
    P(f"כותבים עם {cc('fwrite')}. ארבעה פרמטרים: כתובת הנתונים, גודל של רשומה אחת, כמה רשומות, והקובץ.",
      say=f"כותבים עם {FWRITE}. ארבעה פרמטרים: כתובת הנתונים, גודל של רשומה אחת, כמה רשומות, והקובץ.",
      do=show("w-wrap", "w-code-h5", "w-c1")),
    P(f"את הגודל נותנים תמיד עם {cc('sizeof')}. גודל של מבנה תלוי במערכת, ולכן לא כותבים מספר קבוע.",
      say=f"את הגודל נותנים תמיד עם {SIZEOF}. גודל של מבנה תלוי במערכת, ולכן לא כותבים מספר קבוע.", do=show("w-c2")),
    P("כאן הוא שמונה בתים: שני מספרים שלמים, ארבעה בתים כל אחד.", do=show("w-c3")),
    P(f"המערך {cc('r')} מחזיק שלוש מדידות, וקריאה אחת כותבת את שלושתן ברצף.",
      say="המערך אָר מחזיק שלוש מדידות, וקריאה אחת כותבת את שלושתן ברצף.",
      do=show("w-recs", "w-recs-row0", "w-recs-row1", "w-recs-row2")),
    P("רשומה אפס מתחילה בבית אפס, רשומה אחת בבית שמונה, ורשומה שתיים בבית שש עשרה. הקובץ כולו עשרים וארבעה בתים.",
      hold=0.4),
], stage='<div class="fs-stack">' + f'<div id="w-wrap" class="h">{wc.code("w-code", WRITE, size=30)}</div>'
         + f'<div id="w-recs" class="h">{fs.records("w-recs", ["day", "temp"], [(d, t) for d, t in RECS], offsets=OFFS, hidden=(0, 1, 2), name="temps.bin")}</div>'
         + '</div>',
   panel=st.card("w-c1", "rule", f"🔑 {cc('fwrite(address, size, count, f)')}")
         + st.card("w-c2", "trap", f"⚠️ גודל עם {cc('sizeof')}, לא מספר קבוע")
         + st.card("w-c3", "ex", f"{cc('sizeof(reading)')} כאן: 8"))

read = Scene("read", "קריאה עם fread", [
    P(f"קוראים עם {cc('fread')}, עם אותם ארבעה פרמטרים. בכל קריאה, רשומה אחת נכנסת למשתנה {cc('a')}.",
      say=f"קוראים עם {FREAD}, עם אותם ארבעה פרמטרים. בכל קריאה, רשומה אחת נכנסת למשתנה אֵיי.",
      do=show("d-wrap", "d-code-h2")),
    P(f"{cc('fread')} מחזירה כמה רשומות נקראו. ביקשנו אחת, ולכן התנאי הוא שווה אחת.",
      say=f"{FREAD} מחזירה כמה רשומות נקראו. ביקשנו אחת, ולכן התנאי הוא שווה אחת.", do=show("d-c1", "d-recs-p0")),
    P("הרשומה הראשונה: יום אחת, שמונה עשרה מעלות. פחות מעשרים וחמש, ולא מדפיסים.",
      do=hide("d-code-h2") + show("d-code-h3", "d-recs-r0", "d-recs-no0")),
    P("הסמן מתקדם שמונה בתים. יום שתיים, עשרים ושבע מעלות. מדפיסים שתיים.",
      do=hide("d-recs-p0", "d-recs-r0", "d-code-h3") + show("d-recs-p1", "d-recs-r1", "d-recs-ok1", "d-code-h4", "d-o-o0")),
    P("יום שלוש, עשרים וחמש מעלות. התנאי הוא גדול או שווה, ולכן גם הוא מודפס.",
      do=hide("d-recs-p1", "d-recs-r1") + show("d-recs-p2", "d-recs-r2", "d-recs-ok2", "d-o-o1")),
    P(f"עכשיו הסמן בסוף. {cc('fread')} לא מצליחה לקרוא אף רשומה, ומחזירה אפס. הלולאה נגמרת.",
      say=f"עכשיו הסמן בסוף. {FREAD} לא מצליחה לקרוא אף רשומה, ומחזירה אפס. הלולאה נגמרת.",
      do=hide("d-recs-p2", "d-recs-r2", "d-code-h4") + show("d-recs-p3", "d-code-h2"), hold=0.3),
    P(f"ושימו לב ל-{cc('&a')}: {cc('fread')} צריכה כתובת, כדי לכתוב לתוך המשתנה. זה נכון גם ל-{cc('fwrite')}.",
      say=f"ושימו לב לאמפרסנד אֵיי: {FREAD} צריכה כתובת, כדי לכתוב לתוך המשתנה. זה נכון גם ל{FWRITE}.",
      do=show("d-c2"), hold=0.4),
], stage='<div class="fs-stack">' + f'<div id="d-wrap" class="h">{wc.code("d-code", READ, size=32)}</div>'
         + fs.records("d-recs", ["day", "temp"], RECS, offsets=OFFS, name="temps.bin")
         + fs.console("d-o", [[f"{d} " for d in HOT]]) + '</div>',
   panel=st.card("d-c1", "rule", f"🔑 {cc('while (fread(&a, sizeof(a), 1, f) == 1)')}")
         + st.card("d-c2", "plain", f"{cc('fread')} ו-{cc('fwrite')} מקבלות <b>כתובת</b>: {cc('&a')}"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: פותחים קובץ בינארי בעורך טקסט. מה נכון לגבי הנתונים שבו?"),
    P("נבדוק על קובץ קטן: כתבנו בינארית את המספר אלף, ואחריו את שני התווים איץ' ואַיי.",
      say="נבדוק על קובץ קטן: כתבנו בינארית את המספר אלף, ואחריו את שני התווים אֵייצ' ואַיי.", do=show("e-hex")),
    P("המספר אלף נשמר כארבעה בתים של הערך הבינארי שלו. אין שם את הספרות אחת, אפס, אפס, אפס.",
      do=show(*[f"e-hex-r{k}" for k in range(4)])),
    P("ותו נשמר כבית אחד: הקוד שלו. בדיוק אותו בית שהיה נכתב גם בקובץ טקסט.",
      do=hide(*[f"e-hex-r{k}" for k in range(4)]) + show("e-hex-r4", "e-hex-r5")),
    P("עורך טקסט מציג כל בית כתו. בתי המספר יוצאים סימנים בלי משמעות, והתווים נראים בדיוק כמו שהם.",
      do=hide("e-hex-r4", "e-hex-r5") + show("e-ed")),
    P("לכן: המספרים השלמים לא ניתנים לקריאה, והתווים כן.", do=hide("e-pic") + show("e-op", "e1-ok-b")),
    P("הטענה ההפוכה, שהמספרים קריאים והתווים לא, נפסלת. וגם הטענה שאף אחד מהם לא קריא.",
      do=show("e1-x-a", "e1-x-c")),
    P("הקריאוּת לא תלויה בשאלה אם הם מופיעים יחד. וגם לא תמיד הכול קריא: המספרים לא.", do=show("e1-x-d", "e1-x-e")),
    P(f"המלכודת: לחשוב ש-{cc('fwrite')} כותבת מספר כמו {cc('fprintf')}. היא לא ממירה לספרות. היא מעתיקה בתים.",
      say=f"המלכודת: לחשוב ש{FWRITE} כותבת מספר כמו אֶף פְּרִינְט אֶף. היא לא ממירה לספרות. היא מעתיקה בתים.",
      do=show("e-t"), hold=0.4),
], stage='<div class="swap" style="--swap-h:640px;width:1040px">'
         + '<div id="e-pic" class="fs-stack">'
         + f'<div id="e-hex" class="h fs-stack"><div class="hint">הבתים בקובץ</div>{fs.cells("e-hex", HEX, size=84)}</div>'
         + f'<div id="e-ed" class="h fs-stack"><div class="hint">מה שעורך טקסט מציג</div>{fs.cells("e-edc", SEEN, idx=False, size=84)}</div>'
         + '</div>'
         + f'<div id="e-op" class="h">{st.options("e1", OPTS)}</div></div>',
   panel=f'<div class="qstem"><span class="qid">{Q["id"]}</span>פותחים קובץ בינארי בעורך טקסט. מהי הטענה הנכונה '
         'לגבי הנתונים בו?</div>'
         + st.card("e-t", "trap", f"⚠️ {cc('fwrite')} מעתיקה בתים, לא כותבת ספרות"))

recap = Scene("recap", "סיכום", [
    P(f"לסיכום: קובץ בינארי שומר את הבתים של הרשומות, כולן באותו גודל. פותחים עם {cc('wb')} או {cc('rb')}.",
      say=f"לסיכום: קובץ בינארי שומר את הבתים של הרשומות, כולן באותו גודל. פותחים עם {WB} או {RB}.", do=show("r-1")),
    P(f"כותבים עם {cc('fwrite')} וקוראים עם {cc('fread')}: כתובת, {cc('sizeof')} של רשומה, כמות, וקובץ.",
      say=f"כותבים עם {FWRITE} וקוראים עם {FREAD}: כתובת, {SIZEOF} של רשומה, כמות, וקובץ.", do=show("r-2")),
    P(f"לולאת הקריאה רצה כל עוד {cc('fread')} מחזירה אחת, ובתוכה מסננים.",
      say=f"לולאת הקריאה רצה כל עוד {FREAD} מחזירה אחת, ובתוכה מסננים.", do=show("r-3")),
    P("ובעורך טקסט, תווים נראים, ומספרים לא. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=wc.code("rc-code", READ, size=38),
   panel=st.card("r-1", "rule", f"🔑 {cc(chr(34) + 'wb' + chr(34))} / {cc(chr(34) + 'rb' + chr(34))}")
         + st.card("r-2", "rule", f"🔑 {cc('fwrite(&r, sizeof(r), 1, f)')}")
         + st.card("r-3", "rule", f"🔑 {cc('while (fread(...) == 1)')}")
         + st.card("r-4", "plain", "בעורך: תווים קריאים, מספרים לא"))

VIDEO = Video("F05", "files_strings", "קבצים בינאריים: רשומות עם fwrite ו-fread", [title, idea, write, read, exam, recap],
              bank={"20B-B-Q4d": "b"})
