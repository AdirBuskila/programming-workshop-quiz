# -*- coding: utf-8 -*-
"""F04 · feof ולולאות קריאה נכונות — video script (build: tools/video/vid.py F04).

Source: courses/files_strings/C04.js (lesson + goal). Exam anchor: 22B-A-Q4a (the file `1 2 3 4 5 ` with a space
after every number, read with while (!feof(fptr)) { fscanf; printf; }: how many times does the body run; key e,
"none of the answers", the body runs 6 times). The plan put 22B-A-Q4a on F02 and 23B-A-Q5a (puts/fputs, no feof) here;
they were swapped by topic (F01 solves 23B-A-Q5a). Not a level/boss quiz id.
Avoided on purpose: every C04 quiz case (1 2 3 + space: 4 runs; 1 2 3 with no trailing char: 3 runs; the fgets a/b
file printing b twice; feof after two fgetc on ab; the four-loop MCQ on 1 2 3; the order of the fgetc read-before
loop). Worked example with new data: the sum of `10 20\\n` with while (!feof) gives 50 instead of 30, the cursor and
the end-of-file flag shown character by character, and the fix (check fscanf's return value) gives 30.
Every value is computed in Python and checked by running the C on real files with clang when it is here.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_files_strings as fs
from w_code import cc


def py_feof_loop(text):
    """mirror of: while (!feof(f)) { fscanf(f, "%d", &x); body(x); } for a file of ints separated by whitespace.
    fscanf %d sets the end-of-file flag only when it reads past the last character (it peeks one char after a
    number; a number that ends the file sets it). Returns the x values the body sees."""
    seen, x, pos, eof = [], 0, 0, False
    while not eof:
        while pos < len(text) and text[pos].isspace():
            pos += 1
        if pos == len(text):
            eof = True                        # failed read: x keeps its old value
        else:
            st_ = pos
            while pos < len(text) and not text[pos].isspace():
                pos += 1
            x = int(text[st_:pos])
            if pos == len(text):
                eof = True                    # the peek after the number hit the end
        seen.append(x)
    return seen


# ---------------------------------------------------------------- data (verified)
F1 = "10 20\n"
SEEN1 = py_feof_loop(F1)
assert SEEN1 == [10, 20, 20] and sum(SEEN1) == 50 and sum(map(int, F1.split())) == 30
out, _ = fs.run({"d.txt": F1}, '    int x = 0, s = 0, n = 0; FILE *f = fopen("d.txt", "r");\n'
                               '    while (!feof(f)) { fscanf(f, "%d", &x); s += x; n++; }\n    printf("%d %d", s, n);')
assert out is None or out == "50 3"
out, _ = fs.run({"d.txt": F1}, '    int x, s = 0; FILE *f = fopen("d.txt", "r");\n'
                               '    while (fscanf(f, "%d", &x) == 1) s += x;\n    printf("%d", s);')
assert out is None or out == "30"
out, _ = fs.run({"d.txt": F1}, '    int x; FILE *f = fopen("d.txt", "r");\n'
                               '    fscanf(f, "%d", &x); fscanf(f, "%d", &x); printf("%d ", feof(f) != 0);\n'
                               '    printf("%d ", fscanf(f, "%d", &x)); printf("%d", feof(f) != 0);')
assert out is None or out == "0 -1 1"            # after 20 the flag is still off; the failed read turns it on

# exam 22B-A-Q4a
Q = BANK["22B-A-Q4a"]
assert Q["correctId"] == "e" and "while (!feof(fptr))" in Q["question"]
EXF = "1 2 3 4 5 "
SEEN = py_feof_loop(EXF)
assert len(SEEN) == 6 and SEEN == [1, 2, 3, 4, 5, 5]
out, _ = fs.run({"e.txt": EXF}, '    int x, n = 0; FILE *fptr = fopen("e.txt", "r");\n'
                                '    while (!feof(fptr)) { fscanf(fptr, "%d", &x); printf("%d ", x); n++; }\n'
                                '    printf("| %d", n);')
assert out is None or out == "1 2 3 4 5 5 | 6"
OPTS = [(o["id"], o["value"]) for o in Q["options"]]
assert [v for _, v in OPTS] == ["5 פעמים", "4 פעמים", "מספר אינסופי פעמים", "פעם אחת", "אף תשובה אינה נכונה"]

# ---------------------------------------------------------------- stage pieces
BAD = """int x = 0, sum = 0;
while (!feof(f))
{
    fscanf(f, "%d", &x);
    sum += x;
}"""
GOOD = """int x, sum = 0;
while (fscanf(f, "%d", &x) == 1)
    sum += x;"""
EXAM = """while (!feof(fptr)) {
    fscanf(fptr, "%d", &x);
    printf("%d ", x);
}"""

FEOF, FSCANF, EOF_ = "אֶף אִי אוֹ אֶף", "אֶף סְקַאן אֶף", "אִי אוֹ אֶף"
NOT_FEOF = f"לא {FEOF}"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נבין מתי הפונקציה שבודקת סוף קובץ נהיית אמת, ולמה הלולאה הפופולרית איתה רצה פעם אחת יותר מדי."),
    P("ונפתור את השאלה הזו בדיוק, כמו שהופיעה במבחן.", hold=0.4),
], stage='<div class="kicker">F04 · קבצים ומחרוזות</div><h1>feof ולולאות קריאה נכונות</h1>'
         '<p>מתי feof אמת, ולולאת קריאה שלא רצה פעם אחת יותר מדי.</p>', layout="title")

idea = Scene("idea", "מתי feof אמת", [
    P(f"לכל קובץ פתוח יש דגל של סוף קובץ, ו-{cc('feof')} מחזירה אותו.",
      say=f"לכל קובץ פתוח יש דגל של סוף קובץ, ו{FEOF} מחזירה אותו.", do=show("i-c1")),
    P("הדגל נדלק רק אחרי שקריאה ניסתה לעבור את סוף הקובץ, ונכשלה.", do=show("i-c2")),
    P(f"{cc('feof')} לא מנבאת שהקובץ עומד להיגמר. היא מדווחת שקריאה כבר נכשלה.",
      say=f"{FEOF} לא מנבאת שהקובץ עומד להיגמר. היא מדווחת שקריאה כבר נכשלה.", do=show("i-c3"), hold=0.3),
    P("לכן הכלל: קודם קוראים, ורק אז בודקים אם הקריאה הצליחה, לפי הערך שהיא עצמה מחזירה.", do=show("i-r")),
], stage='<div class="fs-stack">' + st.card("i-c1", "plain", f"{cc('feof(f)')}: הדגל של סוף הקובץ")
         + st.card("i-c2", "ex", "נדלק <b>אחרי</b> קריאה שנכשלה בסוף")
         + st.card("i-c3", "trap", "⚠️ לא מזהה מראש שנשאר רק רווח או ירידת שורה") + '</div>',
   panel=st.card("i-r", "rule", f"🔑 קוראים, ואז בודקים את ערך ההחזרה: {cc('fscanf(...) == 1')}"))

STEP_D = lambda a, b: [f"t-f-d{k}" for k in range(a, b)]
trace = Scene("trace", "הלולאה השגויה", [
    P(f"הנה הלולאה שמופיעה בהרבה תוכניות: כל עוד לא {cc('feof')}, קוראים מספר ומוסיפים לסכום.",
      say=f"הנה הלולאה שמופיעה בהרבה תוכניות: כל עוד {NOT_FEOF}, קוראים מספר ומוסיפים לסכום.", do=show("t-wrap")),
    P("בקובץ: עשר, רווח, עשרים, ובסוף ירידת שורה. הסכום הנכון הוא שלושים.", do=show("t-f", "t-f-p0", "t-e-v0")),
    P("הדגל כבוי, ונכנסים. הקריאה לוקחת עשר. הסכום עשר.",
      do=show("t-code-h2", "t-s-v1") + hide("t-f-p0") + show("t-f-p2", *STEP_D(0, 2))),
    P("הדגל עדיין כבוי. הקריאה מדלגת על הרווח, ולוקחת עשרים. הסכום שלושים.",
      do=hide("t-s-v1", "t-f-p2") + show("t-s-v2", "t-f-p5", *STEP_D(2, 5))),
    P("עכשיו כל המספרים נקראו. אבל בקובץ נשאר עוד תו: ירידת השורה. אף קריאה עוד לא נכשלה, והדגל כבוי.",
      do=show("t-f-r5")),
    P("ולכן הלולאה נכנסת פעם שלישית.", do=hide("t-f-r5") + show("t-code-h4")),
    P(f"{cc('fscanf')} מדלגת על ירידת השורה, ומגיעה לסוף. היא נכשלת, והדגל נדלק.",
      say=f"{FSCANF} מדלגת על ירידת השורה, ומגיעה לסוף. היא נכשלת, והדגל נדלק.",
      do=hide("t-f-p5", "t-e-v0") + show("t-f-p6", "t-f-d5", "t-e-v1")),
    P(f"אבל {cc('x')} לא השתנה: הוא עדיין עשרים. והשורה הבאה מוסיפה אותו שוב. הסכום חמישים.",
      say="אבל אִקְס לא השתנה: הוא עדיין עשרים. והשורה הבאה מוסיפה אותו שוב. הסכום חמישים.",
      do=hide("t-code-h4", "t-s-v2") + show("t-code-h5", "t-s-v3", "t-t")),
    P("רק עכשיו הבדיקה מגלה את הדגל, והלולאה יוצאת. מאוחר מדי.", do=hide("t-code-h5") + show("t-code-h2"), hold=0.4),
], stage='<div class="fs-stack">' + f'<div id="t-wrap" class="h">{wc.code("t-code", BAD, size=32)}</div>'
         + f'<div id="t-f" class="h">{fs.cells("t-f", F1, eof=True, size=66)}</div>'
         + '<div class="fs-row">' + fs.var("t-s", "sum", ["0", "10", "30", "50"]) + fs.var("t-e", "feof", ["0", "1"], w=40)
         + '</div></div>',
   panel=st.card("t-t", "trap", "⚠️ הקריאה נכשלה, אבל הגוף בכל זאת השתמש בערך הישן: 20 נספר פעמיים"))
trace.phrases[1].do += show("t-s-v0")

fix = Scene("fix", "הלולאה הנכונה", [
    P(f"התיקון: לבדוק את מה ש-{cc('fscanf')} מחזירה, ולא את {cc('feof')}.",
      say=f"התיקון: לבדוק את מה ש{FSCANF} מחזירה, ולא את {FEOF}.", do=show("f-wrap", "f-code-h2")),
    P("עשר ועשרים נקראים, וכל קריאה מחזירה אחת.", do=show("f-s-v2")),
    P(f"הקריאה השלישית נכשלת ומחזירה {cc('EOF')}. התנאי לא מתקיים, והגוף לא רץ. הסכום שלושים.",
      say=f"הקריאה השלישית נכשלת ומחזירה {EOF_}. התנאי לא מתקיים, והגוף לא רץ. הסכום שלושים.", do=show("f-r")),
    P("כך זה לא משנה מה התו האחרון בקובץ: רווח, ירידת שורה, או כלום.", hold=0.3),
    P(f"בפתרונות הרשמיים תראו גם צורה אחרת: קריאה לפני הלולאה, ועוד קריאה בסוף הגוף, ממש לפני הבדיקה.",
      do=show("f-c2")),
    P(f"שם {cc('feof')} נבדקת מיד אחרי קריאה, ולכן גם היא לא מעבדת ערך ישן.",
      say=f"שם {FEOF} נבדקת מיד אחרי קריאה, ולכן גם היא לא מעבדת ערך ישן.", hold=0.4),
], stage='<div class="fs-stack">' + f'<div id="f-wrap" class="h">{wc.code("f-code", GOOD, size=38)}</div>'
         + fs.var("f-s", "sum", ["0", "10", "30"]) + '</div>',
   panel=st.card("f-r", "rule", f"🔑 {cc('while (fscanf(f, ' + chr(34) + '%d' + chr(34) + ', &x) == 1)')}")
         + st.card("f-c2", "plain", "צורה רשמית: קריאה לפני הלולאה, ועוד קריאה <b>בסוף</b> הגוף"))

ALL = [f"e-f-d{k}" for k in range(len(EXF))]
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: בקובץ חמישה מספרים, אחת עד חמש, ואחרי כל אחד מהם רווח, גם אחרי החמש.", do=show("e-f")),
    P(f"והלולאה: כל עוד לא {cc('feof')}, קוראים מספר ומדפיסים אותו. כמה פעמים רץ הגוף?",
      say=f"והלולאה: כל עוד {NOT_FEOF}, קוראים מספר ומדפיסים אותו. כמה פעמים רץ הגוף?", do=show("e-wrap")),
    P("חמש הפעמים הראשונות קוראות את חמשת המספרים, ומדפיסות אותם.", do=show(*ALL[:9], "e-f-p9", *[f"e-o-o{k}" for k in range(5)])),
    P("אחרי החמש נשאר רווח. אף קריאה עוד לא נכשלה, והדגל כבוי. אז הלולאה נכנסת פעם שישית.", do=show("e-f-r9")),
    P(f"הקריאה נכשלת בסוף הקובץ, ו-{cc('x')} נשאר חמש. החמש מודפס שוב.",
      say="הקריאה נכשלת בסוף הקובץ, ואִקְס נשאר חמש. החמש מודפס שוב.",
      do=hide("e-f-r9", "e-f-p9") + show("e-f-d9", "e-f-p10", "e-o-o5")),
    P("ועכשיו הדגל דולק, והלולאה נגמרת. הגוף רץ שש פעמים.", do=show("e-c1"), hold=0.3),
    P("שש לא מופיע באפשרויות. לא חמש ולא ארבע, ובטח לא פעם אחת.", do=hide("e-top") + show("e-op", "e1-x-a", "e1-x-b", "e1-x-d")),
    P("ולא אינסוף: הדגל נדלק בקריאה השישית, והלולאה עוצרת.", do=show("e1-x-c")),
    P("לכן התשובה: אף תשובה אינה נכונה.", do=show("e1-ok-e")),
    P("המלכודת היא לענות חמש, כי יש חמישה מספרים. אבל הלולאה לא יודעת שנשאר רק רווח.", do=show("e-t"), hold=0.4),
], stage='<div class="swap" style="--swap-h:640px;width:1000px"><div id="e-top">'
         + f'<div id="e-wrap" class="h">{wc.code("e-code", EXAM, size=30)}</div>'
         + f'<div id="e-f" class="h">{fs.cells("e-f", EXF, eof=True, size=58)}</div>'
         + fs.console("e-o", [[f"{v} " for v in SEEN]]) + '</div>'
         + f'<div id="e-op" class="h">{st.options("e1", OPTS)}</div></div>',
   panel=f'<div class="qstem"><span class="qid">{Q["id"]}</span>בקובץ <code>1 2 3 4 5 </code>, עם רווח אחרי כל מספר. '
         'כמה פעמים מבוצע גוף הלולאה?</div>'
         + st.card("e-c1", "ex", "הגוף רץ <b>6</b> פעמים · הפלט: <code>1 2 3 4 5 5</code>")
         + st.card("e-t", "trap", "⚠️ חמישה מספרים, אבל שש כניסות: הרווח שבסוף לא מדליק את הדגל"))

recap = Scene("recap", "סיכום", [
    P(f"לסיכום: {cc('feof')} נדלקת רק אחרי קריאה שנכשלה בסוף הקובץ, לא לפני.",
      say=f"לסיכום: {FEOF} נדלקת רק אחרי קריאה שנכשלה בסוף הקובץ, לא לפני.", do=show("r-1")),
    P(f"לכן לולאה של כל עוד לא {cc('feof')}, עם קריאה ועיבוד בגוף, מעבדת את הערך האחרון פעמיים.",
      say=f"לכן לולאה של כל עוד {NOT_FEOF}, עם קריאה ועיבוד בגוף, מעבדת את הערך האחרון פעמיים.", do=show("r-2")),
    P("הדרך הנכונה: לבדוק את ערך ההחזרה של הקריאה עצמה. נתראה בשלב הבא, עם קבצים בינאריים.",
      do=show("r-3"), hold=0.6),
], stage=wc.code("r-code", GOOD, size=40),
   panel=st.card("r-1", "rule", f"🔑 {cc('feof')}: אחרי קריאה שנכשלה")
         + st.card("r-2", "trap", f"⚠️ {cc('while (!feof(f))')} + קריאה בגוף: ערך אחרון פעמיים")
         + st.card("r-3", "rule", f"🔑 {cc('fscanf == 1')} · {cc('fgets != NULL')} · {cc('fgetc != EOF')}"))

VIDEO = Video("F04", "files_strings", "feof ולולאות קריאה נכונות", [title, idea, trace, fix, exam, recap],
              bank={"22B-A-Q4a": "e"})
