# -*- coding: utf-8 -*-
"""F02 · קריאת מספרים ומילים עם fscanf — video script (build: tools/video/vid.py F02).

Source: courses/files_strings/C02.js (lesson + goal). Exam anchor: 20B-B-Q3 (a sparse matrix stored in a text file,
read back with fscanf and a one-character look-ahead with fgetc), an open question no guided quiz uses. The video
solves rows 0 and 3 of the example and the trap (fscanf %d skips '\\n', so the row end must be seen with fgetc); the
bank steps (A[2][3], the count of non-zero cells) are not answered.
The plan's anchor 22B-A-Q4a (the `1 2 3 4 5 ` file in a while(!feof) loop) is a feof question: it went to F04.
Avoided on purpose: every C02 quiz case (the sum 19 of 4 10 -3 / 8; 12 abc 5; red  green / blue; abcdefg hi with
%3s). The lesson's rules (fscanf returns how many values it read: 1, 0 on a mismatch, EOF at the end; the loop
condition `== 1`; %s reads one word, adds '\\0', needs no &) are taught as rules with new data: 7 3 / -5 12 (sum
17), 6 9 kg 4 (sum 15, stops on kg), and the words sun moon read into char w[10] with %9s.
Every value is computed in Python and checked by running the C on real files with clang when it is here.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_files_strings as fs
from w_code import cc


def py_scan_ints(text):
    """mirror of while (fscanf(f, "%d", &x) == 1): the values read and the return value that stopped the loop"""
    toks, vals = text.split(), []
    for t in toks:
        try:
            vals.append(int(t))
        except ValueError:
            return vals, 0
    return vals, -1


# ---------------------------------------------------------------- data (verified)
F1 = "7 3\n-5 12\n"
V1, STOP1 = py_scan_ints(F1)
SUMS1 = [sum(V1[:k]) for k in range(len(V1) + 1)]
assert V1 == [7, 3, -5, 12] and STOP1 == -1 and SUMS1 == [0, 7, 10, 5, 17]
SUM_BODY = ('    int x, s = 0, r;\n    FILE *f = fopen("d.txt", "r");\n'
            '    while ((r = fscanf(f, "%d", &x)) == 1) s += x;\n    printf("%d %d", s, r);')
out, _ = fs.run({"d.txt": F1}, SUM_BODY)
assert out is None or out == "17 -1"

F2 = "6 9 kg 4\n"
V2, STOP2 = py_scan_ints(F2)
assert V2 == [6, 9] and STOP2 == 0 and sum(V2) == 15
out, _ = fs.run({"d.txt": F2}, SUM_BODY)
assert out is None or out == "15 0"

F3 = "sun moon\n"
W3 = F3.split()
assert W3 == ["sun", "moon"] and all(len(w) <= 9 for w in W3)
out, _ = fs.run({"w.txt": F3}, '    char w[10]; int n = 0; FILE *f = fopen("w.txt", "r");\n'
                               '    while (fscanf(f, "%9s", w) == 1) printf("%s:%d ", w, (int)strlen(w));')
assert out is None or out == "sun:3 moon:4"
ARR1 = list("sun") + ["\\0"] + ["?"] * 6
ARR2 = list("moon") + ["\\0"] + ["?"] * 5

# exam 20B-B-Q3: the sparse matrix file
Q = BANK["20B-B-Q3"]
assert "correctId" not in Q and "fgetc" in Q["solution"] and 'fscanf(fptr, "%d%d", &num, &j)' in Q["solution"]
FILE_LINES = ["0 4 2 7 4", "1 3 0", "2 9 0 1 1 6 3", "3"]
assert all(l in Q["question"] for l in FILE_LINES)
ROWS, COLS = 4, 5
A = [[0] * COLS for _ in range(ROWS)]
for ln in FILE_LINES:
    t = list(map(int, ln.split()))
    i, pairs = t[0], t[1:]
    for k in range(0, len(pairs), 2):
        A[i][pairs[k + 1]] = pairs[k]
assert A == [[0, 0, 4, 0, 7], [3, 0, 0, 0, 0], [9, 1, 0, 6, 0], [0] * 5]
assert A[0] == [0, 0, 4, 0, 7] and A[3] == [0] * 5
EX_FN = """#define COLS 5
void file_to_sparse_matrix(char *filename, int A[][COLS], int rows, int cols)
{
    int i, j, num; char ch; FILE *fptr = fopen(filename, "r");
    if (!fptr) exit(1);
    for (i = 0; i < rows; i++) for (j = 0; j < cols; j++) A[i][j] = 0;
    for (i = 0; i < rows; i++) {
        fscanf(fptr, "%d", &num);
        while ((ch = fgetc(fptr)) != '\\n') { fscanf(fptr, "%d%d", &num, &j); A[i][j] = num; }
    }
    fclose(fptr);
}"""
out, _ = fs.run({"m.txt": "\n".join(FILE_LINES) + "\n"},
                '    int A[4][COLS], i, j; file_to_sparse_matrix("m.txt", A, 4, 5);\n'
                '    for (i = 0; i < 4; i++) for (j = 0; j < 5; j++) printf("%d ", A[i][j]);', pre=EX_FN)
assert out is None or out.split() == [str(v) for row in A for v in row]
# the trap: reading pairs with fscanf alone runs over the end of row 0 into row 1 ("1 3" taken as a pair)
toks = " ".join(FILE_LINES).split()
assert toks[5:7] == ["1", "3"]                     # after 0 | 4 2 | 7 4 the next "pair" is row 1's number and 3

# ---------------------------------------------------------------- stage pieces
LOOP = """int x, sum = 0;
while (fscanf(f, "%d", &x) == 1)
    sum += x;"""
WORDS = """char w[10];
while (fscanf(f, "%9s", w) == 1)
    printf("%s\\n", w);"""
EXAM = """for (i = 0; i < rows; i++)
{
    fscanf(fptr, "%d", &num);    /* row number */
    while ((ch = fgetc(fptr)) != '\\n')
    {
        fscanf(fptr, "%d%d", &num, &j);
        A[i][j] = num;
    }
}"""

FSCANF, PD, EOF_, AMP = "אֶף סְקַאן אֶף", "אחוז דֵּי", "אִי אוֹ אֶף", "אמפרסנד"
FGETC, PS = "אֶף גֶט סִי", "אחוז אֶס"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נקרא מקובץ טקסט מספרים ומילים, בלולאה שנעצרת בדיוק בסוף הקלט."),
    P("ובסוף נפתור שאלה אמיתית ממבחן: לשחזר מטריצה מקובץ, שורה אחר שורה.", hold=0.4),
], stage='<div class="kicker">F02 · קבצים ומחרוזות</div><h1>קריאת מספרים ומילים עם fscanf</h1>'
         '<p>לקרוא מקובץ טקסט מספרים ומילים בלולאה שנעצרת בדיוק בסוף הקלט.</p>', layout="title")

idea = Scene("idea", "ערך ההחזרה", [
    P(f"{cc('fscanf')} עובדת כמו {cc('scanf')}, רק שהפרמטר הראשון הוא הקובץ שממנו קוראים.",
      say=f"{FSCANF} עובדת כמו סְקַאן אֶף, רק שהפרמטר הראשון הוא הקובץ שממנו קוראים.", do=show("i-wrap")),
    P("והדבר החשוב ביותר בה הוא הערך שהיא מחזירה: כמה ערכים היא הצליחה לקרוא.", do=show("i-c1")),
    P("כשהיא קוראת מספר אחד בהצלחה, היא מחזירה אחת.", do=show("i-c2")),
    P("כשהטקסט לא מתאים לתבנית, למשל אותיות במקום מספר, היא מחזירה אפס.", do=show("i-c3")),
    P(f"וכשהקובץ נגמר לפני שנקרא משהו, היא מחזירה {cc('EOF')}, שהוא מינוס אחת.",
      say=f"וכשהקובץ נגמר לפני שנקרא משהו, היא מחזירה {EOF_}, שהוא מינוס אחת.", do=show("i-c4")),
    P(f"לכן תנאי הלולאה הוא {cc('== 1')}: ממשיכים רק כל עוד נקרא ערך. זה עוצר גם בסוף וגם בשגיאה.",
      say="לכן תנאי הלולאה הוא שווה שווה אחת: ממשיכים רק כל עוד נקרא ערך. זה עוצר גם בסוף וגם בשגיאה.",
      do=show("i-code-h2", "i-r"), hold=0.3),
    P(f"ושימו לב ל-{cc('&x')}: {cc('fscanf')} צריכה את הכתובת של המשתנה, כדי לכתוב לתוכו.",
      say=f"ושימו לב ל{AMP} אִקְס: {FSCANF} צריכה את הכתובת של המשתנה, כדי לכתוב לתוכו.", hold=0.3),
], stage=f'<div id="i-wrap" class="h">{wc.code("i-code", LOOP, size=40)}</div>',
   panel=st.card("i-c1", "plain", "מחזירה: <b>כמה ערכים נקראו</b>")
         + st.card("i-c2", "ex", f"נקרא מספר ← {cc('1')}")
         + st.card("i-c3", "ex", f"טקסט שלא מתאים ← {cc('0')}")
         + st.card("i-c4", "ex", f"סוף הקובץ ← {cc('EOF')} ({cc('-1')})")
         + st.card("i-r", "rule", f"🔑 {cc('while (fscanf(...) == 1)')}"))

STEPS1 = ["7", "3", "-5", "12"]
sum1 = Scene("sum", "דוגמה: סכום", [
    P("דוגמה: בקובץ שתי שורות. בראשונה שבע ושלוש, ובשנייה מינוס חמש ושתים עשרה.", do=show("s-f")),
    P("הקריאה הראשונה מדלגת על רווחים, קוראת שבע ומחזירה אחת. הסכום: שבע.",
      do=show("s-f-h0", "s-sum-v1", "s-ret-v0")),
    P("אחר כך שלוש. הסכום עשר.", do=hide("s-sum-v1") + show("s-sum-v2")),
    P("עכשיו מגיע תו שורה חדשה. גם עליו התבנית אחוז די מדלגת, כמו על רווח, וקוראת מינוס חמש. הסכום חמש.",
      say=f"עכשיו מגיע תו שורה חדשה. גם עליו התבנית {PD} מדלגת, כמו על רווח, וקוראת מינוס חמש. הסכום חמש.",
      do=hide("s-f-h0", "s-sum-v2") + show("s-f-h1", "s-sum-v3")),
    P("ואחר כך שתים עשרה. הסכום שבע עשרה.", do=hide("s-sum-v3") + show("s-sum-v4")),
    P(f"בקריאה הבאה לא נשאר אף מספר. {cc('fscanf')} מחזירה מינוס אחת, והלולאה נגמרת.",
      say=f"בקריאה הבאה לא נשאר אף מספר. {FSCANF} מחזירה מינוס אחת, והלולאה נגמרת.",
      do=hide("s-f-h1", "s-ret-v0") + show("s-ret-v1"), hold=0.3),
    P(f"ובקובץ אחר: שש, תשע, ואז המילה {cc('kg')}. שם {cc('fscanf')} מחזירה אפס.",
      say=f"ובקובץ אחר: שש, תשע, ואז המילה קֵיי גִ'י. שם {FSCANF} מחזירה אפס.",
      do=hide("s-w1") + show("s-w2")),
    P("הלולאה נעצרת עם סכום חמש עשרה, והארבע שאחרי המילה לא נקרא לעולם.", do=show("s-t"), hold=0.4),
], stage='<div class="fs-stack">' + wc.code("s-code", LOOP, size=34)
         + '<div class="swap" style="--swap-h:200px;width:900px">'
         + f'<div id="s-w1">{fs.textfile("s-f", ["7 3", "-5 12"], name="nums.txt", hidden_box=True)}'
         + '<div class="fs-row">' + fs.var("s-sum", "sum", ["0"] + [str(v) for v in SUMS1[1:]])
         + fs.var("s-ret", "fscanf", ["1", "-1"]) + '</div></div>'
         + f'<div id="s-w2" class="h">{fs.textfile("s-g", ["6 9 kg 4"], name="w.txt")}'
         + '<div class="fs-row">' + fs.var("s-sum2", "sum", ["15"]) + fs.var("s-ret2", "fscanf", ["0"]) + '</div></div>'
         + '</div></div>',
   panel=st.card("s-t", "trap", f"⚠️ טקסט שלא מתאים ← {cc('0')}, והלולאה נעצרת לפני סוף הקובץ"))
# the second file's values are shown at once
sum1.phrases[6].do += show("s-sum2-v0", "s-ret2-v0")

words = Scene("words", "קריאת מילים", [
    P(f"ועכשיו מילים. התבנית {cc('%s')} קוראת מילה אחת: רצף תווים עד הרווח או השורה הבאה.",
      say=f"ועכשיו מילים. התבנית {PS} קוראת מילה אחת: רצף תווים עד הרווח או השורה הבאה.", do=show("w-wrap")),
    P(f"כאן לא כותבים {cc('&')} לפני {cc('w')}: שם של מערך הוא כבר כתובת.",
      say=f"כאן לא כותבים {AMP} לפני דַאבֶּל יוּ: שם של מערך הוא כבר כתובת.", do=show("w-code-h2")),
    P("בקובץ שתי מילים: סאן ומון. הקריאה הראשונה מעתיקה למערך את שלוש האותיות של סאן.",
      say="בקובץ שתי מילים: סָאן ומוּן. הקריאה הראשונה מעתיקה למערך את שלוש האותיות של סָאן.", do=show("w-a1")),
    P(f"ומוסיפה אחריהן {cc(chr(92) + '0')}, התו שמסמן סוף מחרוזת. שאר התאים לא נגעו בהם.",
      say="ומוסיפה אחריהן לוכסן אפס, התו שמסמן סוף מחרוזת. שאר התאים לא נגעו בהם.", do=show("w-a1-r3")),
    P("הקריאה השנייה מדלגת על הרווח, וכותבת את מון מתחילת המערך, שוב עם סימן סוף.",
      say="הקריאה השנייה מדלגת על הרווח, וכותבת את מוּן מתחילת המערך, שוב עם סימן סוף.",
      do=hide("w-a1") + show("w-a2", "w-a2-r4")),
    P(f"והמספר תשע ב-{cc('%9s')}? המערך בגודל עשר, ותא אחד שמור לסימן הסוף. כך מילה ארוכה לא תגלוש.",
      say="והמספר תשע בתבנית אחוז תשע אֶס? המערך בגודל עשר, ותא אחד שמור לסימן הסוף. כך מילה ארוכה לא תגלוש.",
      do=hide("w-code-h2") + show("w-r"), hold=0.4),
], stage='<div class="fs-stack">' + f'<div id="w-wrap" class="h">{wc.code("w-code", WORDS, size=36)}</div>'
         + '<div class="swap" style="--swap-h:130px;width:1000px">'
         + f'<div id="w-a1" class="h">{fs.cells("w-a1", ARR1, label="w", size=70)}</div>'
         + f'<div id="w-a2" class="h">{fs.cells("w-a2", ARR2, label="w", size=70)}</div></div></div>',
   panel=st.card("w-r", "rule", f"🔑 {cc('char w[10]')} ← {cc('%9s')}: תא אחד ל-{cc(chr(39) + chr(92) + '0' + chr(39))}"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מטריצה דלילה, שרוב האיברים בה אפס, שמורה בקובץ טקסט בדרך חסכונית.", do=show("e-f")),
    P("כל שורה בקובץ מתחילה במספר השורה, ואחריו זוגות: ערך שאינו אפס, ומספר העמודה שלו.", do=show("e-f-h0")),
    P("בשורה אפס: הערך ארבע בעמודה שתיים, והערך שבע בעמודה ארבע. צריך לשחזר את המטריצה.", do=show("e-a0")),
    P(f"הקושי: {cc('%d')} מדלגת על ירידת שורה. היא לא תגלה לנו מתי שורה נגמרה.",
      say=f"הקושי: {PD} מדלגת על ירידת שורה. היא לא תגלה לנו מתי שורה נגמרה.", do=show("e-t")),
    P("מי שקורא רק זוגות, ימשיך אחרי שבע וארבע לשורה הבאה, ויקרא אחת ושלוש כאילו היו זוג.", hold=0.3),
    P(f"הפתרון הרשמי: אחרי כל מספר, מציצים בתו אחד עם {cc('fgetc')}.",
      say=f"הפתרון הרשמי: אחרי כל מספר, מציצים בתו אחד עם {FGETC}.", do=show("e-wrap", "e-code-h3")),
    P("קוראים את מספר השורה, אפס. התו שאחריו הוא רווח, ולכן יש עוד זוג.",
      do=hide("e-code-h3") + show("e-code-h4")),
    P("קוראים ארבע ושתיים, וכותבים ארבע בעמודה שתיים.", do=hide("e-code-h4") + show("e-code-h6", "e-code-h7", "e-a0-r2")),
    P("שוב רווח. קוראים שבע וארבע, וכותבים שבע בעמודה ארבע.", do=hide("e-a0-r2") + show("e-a0-r4")),
    P(f"עכשיו התו הוא {cc(chr(92) + 'n')}. הלולאה הפנימית נגמרת, ועוברים לשורה הבאה בדיוק בזמן.",
      say="עכשיו התו הוא תו שורה חדשה. הלולאה הפנימית נגמרת, ועוברים לשורה הבאה בדיוק בזמן.",
      do=hide("e-code-h6", "e-code-h7", "e-a0-r4", "e-f-h0") + show("e-code-h4", "e-ok"), hold=0.3),
    P("ושורה שלוש? יש בה רק מספר השורה. התו שאחריו הוא ירידת שורה, ולכן אין זוגות בכלל.",
      do=hide("e-code-h4") + show("e-f-h3")),
    P("והשורה נשארת כולה אפסים, כי הפונקציה איפסה את המטריצה לפני הקריאה.", do=show("e-z"), hold=0.4),
], stage='<div class="fs-stack">'
         + fs.textfile("e-f", FILE_LINES, name="sparse.txt", size=30, hidden_box=True)
         + f'<div id="e-wrap" class="h">{wc.code("e-code", EXAM, size=25)}</div></div>',
   panel=f'<div class="qstem"><span class="qid">{Q["id"]}</span>שחזרו מטריצה דלילה מקובץ טקסט: '
         'בכל שורה מספר השורה, ואחריו זוגות ערך ועמודה.</div>'
         + f'<div id="e-a0" class="h">{fs.cells("e-a0", [str(v) for v in A[0]], label="A[0]", size=56)}</div>'
         + st.card("e-t", "trap", f"⚠️ {cc('%d')} מדלגת על {cc(chr(39) + chr(92) + 'n' + chr(39))}: לא רואים איפה השורה נגמרה")
         + st.card("e-ok", "rule", f"🔑 {cc('fgetc')} אחרי כל מספר: רווח = עוד זוג, {cc(chr(39) + chr(92) + 'n' + chr(39))} = סוף השורה")
         + st.card("e-z", "plain", "שורה בלי זוגות נשארת אפסים"))

recap = Scene("recap", "סיכום", [
    P(f"לסיכום: {cc('fscanf')} מחזירה כמה ערכים נקראו. אחת בהצלחה, אפס כשהטקסט לא מתאים, ומינוס אחת בסוף.",
      say=f"לסיכום: {FSCANF} מחזירה כמה ערכים נקראו. אחת בהצלחה, אפס כשהטקסט לא מתאים, ומינוס אחת בסוף.",
      do=show("r-1")),
    P(f"לולאת הקריאה: כל עוד {cc('fscanf')} מחזירה אחת.", say=f"לולאת הקריאה: כל עוד {FSCANF} מחזירה אחת.",
      do=show("r-2")),
    P(f"{cc('%d')} ו-{cc('%s')} מדלגות על רווחים ועל ירידות שורה. כשהשורה חשובה, מציצים עם {cc('fgetc')}.",
      say=f"{PD} ו{PS} מדלגות על רווחים ועל ירידות שורה. כשהשורה חשובה, מציצים עם {FGETC}.", do=show("r-3")),
    P("ומילה נקראת למערך עם רוחב קטן באחד מגודלו. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=wc.code("r-code", LOOP, size=40),
   panel=st.card("r-1", "rule", f"🔑 מחזירה {cc('1')} / {cc('0')} / {cc('EOF')}")
         + st.card("r-2", "rule", f"🔑 {cc('while (fscanf(f, ...) == 1)')}")
         + st.card("r-3", "trap", f"⚠️ {cc('%d')} מדלגת על {cc(chr(39) + chr(92) + 'n' + chr(39))}")
         + st.card("r-4", "rule", f"🔑 {cc('char w[10]')} ← {cc('%9s')}"))

VIDEO = Video("F02", "files_strings", "קריאת מספרים ומילים עם fscanf", [title, idea, sum1, words, exam, recap],
              bank={"20B-B-Q3": None})
