# -*- coding: utf-8 -*-
"""T06 · קריאה מקבצים — video script (build: tools/video/vid.py T06).

Source: courses/c_traps/C06.js (lesson + goal). Exam part: an ORIGINAL "בסגנון מבחן" output question (bank={}):
the file holds "abcde\\nfg" (no newline at the end) and the loop while (fgets(st, 4, f)) printf("%d", strlen(st))
prints 332 (pieces "abc", "de\\n", "fg").
Why no bank anchor: the plan's candidates 21B-A-Q5 and 19B-B-Q5 are sizeof questions with no file in them (21B-A-Q5
went to T04). Every free file MCQ in the bank is assigned by the plan to the files_strings course (20B-B-Q4d,
22B-B-Q4c, 22B-A-Q4a, 23B-A-Q5a, 21B-B-Q4d), 24B-A-Q6 (fgets(st, 2, f) on "1234") is a quiz id, and 25B-A-Q6 /
20B-A-Q4a are boss items. The original question is not a twin of 24B-A-Q6: different buffer size, a newline in the
file, and it asks for lengths.
Avoided on purpose: every C06 quiz case — the (c = fgetc(f)) != EOF loop on "abc", the missing parentheses on "hi",
the while (!feof(f)) loop on "1 2 3", strlen after fgets on "ab\\ncd\\n", fscanf's return on "5 x", fopen of a missing
file. The feof rule is stated as a rule, with no traced example.
Worked examples: why fgetc's result needs an int (char c and the byte 255: implementation-defined signedness, so no
output is claimed: the loop may stop early or never stop); fgets on "hi\\nyo\\n" printed between brackets.
Every printed value is computed here, and checked by compiling the C with clang when it is on the machine (the
program writes the file itself).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_code as wc
import w_c_traps as ct
from w_code import cc


def prog(body, content):
    lit = content.replace("\\", "\\\\").replace("\n", "\\n")
    return ("#include <stdio.h>\n#include <string.h>\nint main(void)\n{\n"
            f'    FILE *f = fopen("t06.txt", "w");\n    fputs("{lit}", f);\n    fclose(f);\n'
            '    f = fopen("t06.txt", "r");\n' + body + "\n    fclose(f);\n    remove(\"t06.txt\");\n    return 0;\n}\n")


def fgets_all(content, n):
    """the strings successive fgets(st, n, f) calls return: up to n-1 chars, stopping after a newline"""
    out, i = [], 0
    while i < len(content):
        j = i
        while j < len(content) and j - i < n - 1:
            j += 1
            if content[j - 1] == "\n":
                break
        out.append(content[i:j])
        i = j
    return out


# ---------------------------------------------------------------- data (verified)
EOF = -1                                                   # the usual value; the code only compares with EOF
assert 255 - 256 == EOF                                    # byte 255 read into a signed char becomes -1
F1 = "hi\nyo\n"
G1 = fgets_all(F1, 10)
assert G1 == ["hi\n", "yo\n"]
r = wc.c_run(prog('    char st[10];\n    while (fgets(st, 10, f))\n        printf("[%d]", (int)strlen(st));', F1))
assert r is None or r == "[3][3]"                         # the newline is in the string (printed form: see stage)

FX = "abcde\nfg"
GX = fgets_all(FX, 4)
assert GX == ["abc", "de\n", "fg"]
OUTX = "".join(str(len(g)) for g in GX)
assert OUTX == "332"
WRONG_LINES = "".join(str(len(l)) for l in FX.split("\n"))
assert WRONG_LINES == "52"                                 # "two lines" thinking
r = wc.c_run(prog('    char st[4];\n    while (fgets(st, 4, f))\n        printf("%d", (int)strlen(st));', FX))
assert r is None or r == OUTX

# ---------------------------------------------------------------- stage pieces
EX1 = """char c;
while ((c = fgetc(f)) != EOF)
    putchar(c);"""
EX2 = """char st[10];
while (fgets(st, 10, f))
    printf("[%s]", st);"""
EXQ = """FILE *f = fopen("t.txt", "r");
char st[4];
while (fgets(st, 4, f))
    printf("%d", (int)strlen(st));
fclose(f);"""
FG, FGS = "אֶף גֶט סִי", "אֶף גֶטְס"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נחשב מה מדפיסות לולאות שקוראות מקובץ."),
    P("נראה למה התו שנקרא צריך משתנה שלם, מה עושה תו סוף השורה, ונפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">T06 · מלכודות C</div><h1>קריאה מקבצים</h1>'
         '<p>לחשב מה מדפיסה לולאת קריאה מקובץ, ולזהות את המלכודות של EOF, של feof ושל fgets.</p>', layout="title")

eof = Scene("eof", "תו או סוף קובץ", [
    P(f"{cc('fgetc')} קוראת תו אחד מהקובץ ומחזירה את הקוד שלו: מספר בין אפס למאתיים חמישים וחמש.",
      say=f"{FG} קוראת תו אחד מהקובץ ומחזירה את הקוד שלו: מספר בין אפס למאתיים חמישים וחמש.", do=show("f-c1")),
    P("ובסוף הקובץ היא מחזירה קבוע מיוחד, אִי אוֹ אֶף, שבדרך כלל שווה מינוס אחת.", do=show("f-c2")),
    P("הוא נבחר כך שלא ייפול על אף תו. אבל בשביל זה צריך מקום לכל המאתיים חמישים ושישה ערכים, ועוד אחד.", hold=0.2),
    P("ולכן את התוצאה שומרים במשתנה שלם, אִינְט. בקוד הזה היא נשמרת בצָ'אר, וזאת המלכודת.", do=show("f-wrap", "f-code-h1")),
    P("צָ'אר מחזיק רק מאתיים חמישים ושישה ערכים. אז אחד מהתווים חייב להתנגש עם סוף הקובץ, או שסוף הקובץ ילך לאיבוד.",
      do=hide("f-code-h1") + show("f-code-h2")),
    P("אם צָ'אר הוא עם סימן, הבית מאתיים חמישים וחמש הופך למינוס אחת, והלולאה נעצרת באמצע הקובץ.", do=show("f-t1")),
    P("ואם הוא בלי סימן, הוא לעולם לא שווה מינוס אחת, והלולאה לא נגמרת אף פעם.", do=show("f-t2")),
    P("איזה מהשניים? זה תלוי במהדר. לכן אין כאן פלט אחד נכון, והתיקון פשוט: אִינְט.",
      do=hide("f-code-h2") + show("f-ok"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="f-wrap" class="h">{wc.code("f-code", EX1, size=36)}</div></div>',
   panel=st.card("f-c1", "ex", f"{cc('fgetc')}: קוד בין 0 ל-255")
         + st.card("f-c2", "ex", f"בסוף הקובץ: {cc('EOF')}, בדרך כלל −1")
         + st.card("f-t1", "trap", "⚠️ char עם סימן: הבית 255 נראה כמו EOF, עצירה מוקדמת")
         + st.card("f-t2", "trap", "⚠️ char בלי סימן: אף פעם לא EOF, לולאה אינסופית")
         + st.card("f-ok", "rule", f"🔑 {cc('int c;')} לתוצאה של {cc('fgetc')}"))

fgets = Scene("fgets", "שורה עם סוף שורה", [
    P(f"{cc('fgets')} קוראת שורה לתוך מחרוזת. היא מקבלת את המחרוזת, את הגודל שלה, ואת הקובץ.",
      say=f"{FGS} קוראת שורה לתוך מחרוזת. היא מקבלת את המחרוזת, את הגודל שלה, ואת הקובץ.", do=show("g-wrap")),
    P("היא עוצרת באחד משני מקרים: אחרי תו סוף שורה, או כשנשאר מקום רק לתו הסיום.", do=show("g-c1")),
    P("והחלק שמפתיע: את תו סוף השורה היא משאירה בתוך המחרוזת.", do=show("g-c2")),
    P("בקובץ שתי שורות: הַיי ויוֹ. כל אחת נגמרת בסוף שורה.", do=show("g-file")),
    P("הקריאה הראשונה מחזירה הַיי, ואחריה תו סוף השורה.", do=show("g-file-r0", "g-file-r1", "g-file-r2")),
    P("לכן הסוגר שסוגר כל מילה מודפס כבר בשורה הבאה, ולא צמוד אליה.", do=show("g-out")),
    P("כשהקובץ נגמר, היא מחזירה נָאל, והלולאה נעצרת. בגלל זה התנאי הוא הקריאה עצמה.",
      do=hide("g-file-r0", "g-file-r1", "g-file-r2") + show("g-c3")),
    P("וזה גם הכלל ל-אֶף אֶי אוֹ אֶף: הוא נעשה אמת רק אחרי שקריאה כבר נכשלה. לכן בודקים את מה שהקריאה מחזירה.",
      do=show("g-c4"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="g-wrap" class="h">{wc.code("g-code", EX2, size=34)}</div>'
         + ct.cells("g-file", ["h", "i", "\\n", "y", "o", "\\n"], hidden=True, small=True)
         + '<div id="g-out" class="ct-con h"><span class="ct-conl">פלט</span><span class="ct-cono">[hi\n][yo\n]</span></div>'
         + '</div>',
   panel=st.card("g-c1", "ex", "עוצרת אחרי \\n, או אחרי גודל פחות 1 תווים")
         + st.card("g-c2", "trap", "⚠️ ה-\\n נשאר בתוך המחרוזת")
         + st.card("g-c3", "rule", f"🔑 בסוף הקובץ: {cc('NULL')}, והלולאה נעצרת")
         + st.card("g-c4", "rule", f"🔑 {cc('feof')} אמת רק אחרי קריאה שנכשלה"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן. בקובץ שתי שורות: אֵיי בִּי סִי דִי אִי ואז סוף שורה, ואחר כך אֶף גִ'י, בלי סוף שורה.",
      do=show("e-wrap", "e-file")),
    P("מה מדפיסה התוכנית? שימו לב לגודל: המחרוזת היא של ארבעה תווים בלבד.", do=show("e-code-h2")),
    P("לכן כל קריאה לוקחת לכל היותר שלושה תווים. התא הרביעי שמור לתו הסיום.", do=hide("e-code-h2") + show("e-code-h3", "e-c1")),
    P("קריאה ראשונה: אֵיי בִּי סִי. שלושה תווים, ולא הגענו לסוף השורה. מודפס שלוש.",
      do=show("e-file-r0", "e-file-r1", "e-file-r2", "e-out-o0")),
    P("קריאה שנייה ממשיכה מאותו מקום: דִי, אִי, ותו סוף השורה. שוב שלושה, ומודפס שלוש.",
      do=hide("e-file-r0", "e-file-r1", "e-file-r2") + show("e-file-r3", "e-file-r4", "e-file-r5", "e-out-o1")),
    P("קריאה שלישית: אֶף גִ'י, והקובץ נגמר. שני תווים, ומודפס שתיים.",
      do=hide("e-file-r3", "e-file-r4", "e-file-r5") + show("e-file-r6", "e-file-r7", "e-out-o2")),
    P("הקריאה הרביעית לא מוצאת כלום ומחזירה נָאל. הלולאה נגמרת. הפלט: שלוש, שלוש, שתיים.",
      do=hide("e-file-r6", "e-file-r7", "e-code-h3"), hold=0.3),
    P("המלכודת: מי שחושב ששורה נקראת תמיד בבת אחת, יענה חמש ושתיים.", do=show("e-t1")),
    P("ומי ששוכח שתו סוף השורה נכנס למחרוזת, יספור שתיים בקריאה השנייה במקום שלוש.", do=show("e-t2")),
    P("בנימוק כותבים את שני הכללים: גודל פחות אחד, ותו סוף השורה נשאר בפנים.", do=show("e-ok"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="e-wrap" class="h">{wc.code("e-code", EXQ, size=30)}</div>'
         + ct.cells("e-file", ["a", "b", "c", "d", "e", "\\n", "f", "g"], hidden=True, small=True)
         + ct.console("e-out", list(OUTX)) + '</div>',
   panel='<div class="qstem"><span class="qid">בסגנון מבחן</span>מה מדפיסה התוכנית? נמקו.</div>'
         + st.card("e-c1", "ex", f"{cc('fgets(st, 4, f)')}: עד 3 תווים בכל קריאה")
         + st.card("e-t1", "trap", "⚠️ שורה לא תמיד נקראת בבת אחת")
         + st.card("e-t2", "trap", "⚠️ ה-\\n נספר באורך")
         + st.card("e-ok", "rule", "🔑 עד גודל − 1 תווים, וה-\\n נשאר בפנים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: את התוצאה של אֶף גֶט סִי שומרים באִינְט, כדי שסוף הקובץ לא יתבלבל עם תו.", do=show("r-1")),
    P("אֶף גֶטְס קוראת עד סוף השורה, או עד הגודל פחות אחד, ומשאירה את תו סוף השורה בפנים.", do=show("r-2")),
    P("בסוף הקובץ היא מחזירה נָאל, ולכן הקריאה עצמה היא תנאי הלולאה.", do=show("r-3")),
    P("ואֶף אֶי אוֹ אֶף נעשה אמת רק אחרי קריאה שנכשלה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="ct-stack">' + wc.code("r-code", "int c;\nwhile ((c = fgetc(f)) != EOF)\n    ...", size=34) + '</div>',
   panel=st.card("r-1", "rule", f"🔑 {cc('int c')} ל-{cc('fgetc')}")
         + st.card("r-2", "rule", "🔑 fgets: עד גודל − 1, וה-\\n בפנים")
         + st.card("r-3", "rule", f"🔑 {cc('while (fgets(...))')}")
         + st.card("r-4", "trap", "⚠️ feof אמת רק אחרי קריאה שנכשלה"))

VIDEO = Video("T06", "c_traps", "קריאה מקבצים", [title, eof, fgets, exam, recap], bank={})
