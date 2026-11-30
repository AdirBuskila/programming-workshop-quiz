# -*- coding: utf-8 -*-
"""D04 · מטריצה סטטית לדינמית — video script (build: tools/video/vid.py D04).

Source: courses/dyn_2d/C04.js (lesson + goal). Exam anchor: 19B-A-Q3 (a static matrix A[][COLS] -> a new dynamic B
of the odd elements of the rows whose sum is even, the row sizes S and the row count by reference), an open
question (bank key None) that no guided quiz uses. The video solves it on the exam's own example: which rows go in
(sums 170, 141, 106, 210, 212; row 4 is all even), the row sizes 2, 4, 6, and the per-row code; trap: a row whose sum
is even but has no odd element. Shown with `% 2 != 0` (the bank's note: `% 2 == 1` misses negative odd numbers).
Avoided on purpose: every C04 quiz case (sum(S, 3) vs sum(m, 3) as a question; the 2x2 {1,2},{3,4} copy with
B[0][0] = 9; the B[i][j] = ___ blank as a question; the lower-triangle copy of 1..9 summing to 34; the order task).
Worked example: a new 2x3 static matrix {4,7,1},{9,2,6} copied by to_dynamic, and the memory picture of why
int A[][3] is not int **.
Every value is computed here and checked by compiling the C with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_dyn_2d as d2
from w_code import cc

# ---------------------------------------------------------------- data (verified)
S = [[4, 7, 1], [9, 2, 6]]
TODYN = """#define COLS 3
int **to_dynamic(int A[][COLS], int rows)
{
    int i, j;
    int **B = (int **)calloc(rows, sizeof(int *));
    for (i = 0; i < rows; i++)
    {
        B[i] = (int *)calloc(COLS, sizeof(int));
        for (j = 0; j < COLS; j++)
            B[i][j] = A[i][j];
    }
    return B;
}"""
r = wc.c_run(d2.c_main(TODYN + "\n", '    int S[2][COLS] = {{4, 7, 1}, {9, 2, 6}}, i, j;\n'
                       '    int **B = to_dynamic(S, 2);\n'
                       '    for (i = 0; i < 2; i++) for (j = 0; j < COLS; j++) printf("%d ", B[i][j]);\n'
                       '    printf("%d", (int)((char *)S[1] - (char *)S[0]));'))
assert r is None or r.split() == ["4", "7", "1", "9", "2", "6", "12"]   # S[1] is 3 ints (12 bytes) after S[0]

# exam 19B-A-Q3
Q = BANK["19B-A-Q3"]
assert "COLS" in Q["question"] and "correctId" not in Q
A = [[20, 14, 10, 13, 33, 80], [40, 10, 55, 11, 12, 13], [15, 16, 17, 18, 19, 21], [41, 43, 53, 41, 17, 15],
     [10, 20, 30, 40, 50, 62]]
for row in A:
    assert " ".join(map(str, row)) in Q["question"]
SUMS = [sum(rw) for rw in A]
assert SUMS == [170, 141, 106, 210, 212]
ODD = [[v for v in rw if v % 2] for rw in A]
TAKE = [i for i, rw in enumerate(A) if sum(rw) % 2 == 0 and ODD[i]]
assert TAKE == [0, 2, 3] and [len(ODD[i]) for i in TAKE] == [2, 4, 6]
BROWS = [ODD[i] for i in TAKE]
assert BROWS == [[13, 33], [15, 17, 19, 21], [41, 43, 53, 41, 17, 15]]
SOL = Q["solution"].replace(" ", "")
assert "(*S)[*prows]=odd_count;" in SOL and "(*prows)++;" in SOL and "sum%2==0&&odd_count>0" in SOL
ROWC = """sum = odd_count = k = 0;
for (j = 0; j < cols; j++)
{
    sum += A[i][j];
    odd_count += A[i][j] % 2 != 0;
}
if (sum % 2 == 0 && odd_count > 0)
{
    B[*prows] = (int *)calloc(odd_count, sizeof(int));
    for (j = 0; j < cols; j++)
        if (A[i][j] % 2 != 0)
            B[*prows][k++] = A[i][j];
    (*S)[*prows] = odd_count;
    (*prows)++;
}"""
FUNC = ("#define COLS 6\nint **f(int A[][COLS], int rows, int cols, int **S, int *prows)\n{\n"
        "    int i, j, k, sum, odd_count, **B;\n    *prows = 0;\n    B = (int **)calloc(rows, sizeof(int *));\n"
        "    *S = (int *)calloc(rows, sizeof(int));\n    for (i = 0; i < rows; i++)\n    {\n"
        + "\n".join("        " + ln for ln in ROWC.split("\n")) + "\n    }\n    return B;\n}\n")
init = ", ".join("{" + ", ".join(map(str, rw)) + "}" for rw in A)
r = wc.c_run(d2.c_main(FUNC, f'    int A[5][COLS] = {{{init}}}, *S, n, i, j;\n    int **B = f(A, 5, 6, &S, &n);\n'
                       '    printf("%d |", n);\n    for (i = 0; i < n; i++) { printf(" %d:", S[i]); '
                       'for (j = 0; j < S[i]; j++) printf(" %d", B[i][j]); }'))
assert r is None or r == "3 | 2: 13 33 4: 15 17 19 21 6: 41 43 53 41 17 15"
SIG = "int **f(int A[][COLS], int rows, int cols,\n        int **S, int *prows)"

BSAY, ASAY = "בִּי", "אֵי"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעתיק מטריצה סטטית למטריצה דינמית חדשה.", hold=0.2),
    P("נבין למה מטריצה סטטית היא לא מצביע למצביע, ונפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">D04 · מערכים דינמיים ודו-ממדיים</div><h1>מטריצה סטטית לדינמית</h1>'
         '<p>להעתיק A[][N] למטריצה דינמית חדשה, ולהבחין בין int A[][N] ל-int **.</p>', layout="title")

mem = Scene("mem", "שני ציורים", [
    P("קודם נשווה את שני הציורים בזיכרון. מטריצה סטטית של שתי שורות ושלוש עמודות היא בלוק אחד.", do=show("s1")),
    P("שורה אפס, ומיד אחריה שורה אחת. אין שום מצביע ביניהן.", do=show("s1-hr0", "s1-hr1")),
    P("איך המחשב מוצא את שורה אחת? הוא מחשב: ההתחלה, ועוד שלושה תאים. בשביל זה הוא חייב לדעת את מספר העמודות.",
      do=hide("s1-hr0") + show("m-c1")),
    P("ומטריצה דינמית, כמו שראינו: מערך של מצביעים, ושורות במקומות אחרים.", do=hide("s1-hr1") + show("s2")),
    P("כאן את שורה אחת לא מחשבים. קוראים את הכתובת שלה מתוך התא במערך המצביעים.", do=show("s2-hp1", "s2-hr1", "m-c2")),
    P(f"לכן אלה שני טיפוסים שונים: {cc('int A[][3]')} הוא מצביע לשורה, ו-{cc('int **')} מצביע למצביע.",
      say="לכן אלה שני טיפוסים שונים: אִינְט אֵי עם עמודות שלוש הוא מצביע לשורה, ואִינְט כוכבית כוכבית מצביע למצביע.",
      do=hide("s2-hp1", "s2-hr1") + show("m-r")),
    P("מי שמעביר מטריצה סטטית לפונקציה שמצפה למצביע למצביע, יגרום לה לקרוא מספרים כאילו היו כתובות.", do=show("m-t")),
    P("המהדר יזהיר, ואם מריצים בכל זאת, התוכנית קורסת או קוראת זבל.", hold=0.4),
], stage='<div class="d2-stack">' + d2.block("s1", S, name="S", hidden=True)
         + d2.matrix("s2", S, name="B", vtype="int **", hidden=True, maxw=640) + '</div>',
   panel=st.card("m-c1", "ex", f"סטטית: {cc('S[1]')} = ההתחלה + 3 תאים (מחושב)")
         + st.card("m-c2", "ex", f"דינמית: {cc('B[1]')} נקרא מתוך מערך המצביעים")
         + st.card("m-r", "rule", f"🔑 {cc('int A[][3]')} ≠ {cc('int **')}")
         + st.card("m-t", "trap", "⚠️ סטטית לפונקציה של int **: מספרים נקראים ככתובות"))

copy = Scene("copy", "ההעתקה", [
    P("עכשיו נכתוב פונקציה שמעתיקה. הפרמטר הסטטי נכתב עם קבוע עמודות, שמוגדר מעל הפונקציה.",
      do=show("c-code", "c-code-h1", "c-code-h2")),
    P("הפלט הוא מטריצה דינמית חדשה. קודם מערך המצביעים.", do=hide("c-code-h1", "c-code-h2") + show("c-code-h5", "c2-outer")),
    P("ואז, בכל שורה: מקצים שורה חדשה, ומעתיקים אליה תא אחרי תא מאותו מקום בדיוק.",
      do=hide("c-code-h5") + show("c-code-h8", "c-code-h10", "c2-row0", "c1-hr0")),
    P("ארבע, שבע, אחת נכנסים לשורה אפס.", do=show("c2-v0_0", "c2-v0_1", "c2-v0_2")),
    P("ותשע, שתיים, שש לשורה אחת.", do=hide("c1-hr0") + show("c1-hr1", "c2-row1", "c2-v1_0", "c2-v1_1", "c2-v1_2")),
    P("בסוף מחזירים את המטריצה החדשה. היא עצמאית: יש לה זיכרון משלה, נפרד מהמקור.",
      do=hide("c-code-h8", "c-code-h10", "c1-hr1") + show("c-code-h12", "c-r"), hold=0.3),
    P(f"ואת המקור הסטטי לא משחררים עם {cc('free')}. הוא לא הוקצה דינמית.",
      say="ואת המקור הסטטי לא משחררים עם פְרִי. הוא לא הוקצה דינמית.", do=hide("c-code-h12") + show("c-t"), hold=0.4),
], stage='<div class="d2-row">' + wc.code("c-code", TODYN, size=22)
         + '<div class="d2-stack">' + d2.block("c1", S, name="S", maxw=420)
         + d2.matrix("c2", S, name="B", build=True, vals_hidden=True, maxw=420) + '</div></div>',
   panel=st.card("c-r", "rule", f"🔑 מקצים חדש, ואז {cc('B[i][j] = A[i][j]')} בלולאה כפולה")
         + st.card("c-t", "trap", f"⚠️ אין {cc('free')} למטריצה הסטטית"))

labels = [f"sum={s}" for s in SUMS]
exam1 = Scene("exam1", "שאלה ממבחן", [
    P("שאלה ממבחן. הקלט: מטריצה סטטית של מספרים, עם קבוע עמודות.", do=show("q-g")),
    P("הפלט: מטריצה דינמית, רק מהשורות שהסכום שלהן זוגי. ומכל שורה כזו מעתיקים רק את האיברים האי-זוגיים.",
      do=show("q-sigw")),
    P("ויש תנאי נוסף: שורה עם סכום זוגי, שכל האיברים שלה זוגיים, לא נכנסת.", do=show("q-c3")),
    P("את מספר השורות ואת מערך הגדלים מחזירים דרך פרמטרים, כי בריטרן אפשר להחזיר רק דבר אחד.",
      do=show("q-sig-h2")),
    P("נעבור על הדוגמה. נחשב סכום לכל שורה.",
      do=hide("q-sig-h2") + show("q-g-lb0", "q-g-lb1", "q-g-lb2", "q-g-lb3", "q-g-lb4")),
    P("שורה אחת: מאה ארבעים ואחת. סכום אי-זוגי, והשורה בחוץ.", do=show("q-g-dim1")),
    P("שורה ארבע: מאתיים ושתים עשרה, זוגי. אבל כל המספרים בה זוגיים, אז גם היא בחוץ.", do=show("q-g-dim4", "q-g-hr4")),
    P("נשארות שורות אפס, שתיים ושלוש. לכן מספר השורות שמוחזר הוא שלוש.",
      do=hide("q-g-hr4") + show("q-g-hr0", "q-g-hr2", "q-g-hr3", "q-c4"), hold=0.3),
], stage='<div class="d2-stack">' + d2.grid("q-g", A, labels=labels, hidden=True, cw=62) + '<div id="q-sigw" class="h">' + wc.code("q-sig", SIG, size=24) + '</div></div>',
   panel=f'<div class="qstem"><span class="qid">{Q["id"]}</span>מ-{cc("A")} הסטטית: רק שורות עם סכום זוגי, '
         'ומהן רק האיברים האי-זוגיים.</div>'
         + st.card("q-c3", "trap", "⚠️ סכום זוגי, אבל כולה זוגית? לא נכנסת")
         + st.card("q-c4", "ex", f"שורות 0, 2, 3 · {cc('*prows')} = 3"))

exam2 = Scene("exam2", "הקוד לכל שורה", [
    P("עכשיו הקוד שמטפל בשורה אחת. בלולאה אחת סוכמים, וגם סופרים כמה איברים אי-זוגיים יש.",
      do=show("p-code-h3", "p-code-h4", "p-code-h5")),
    P("התנאי: סכום זוגי, וגם לפחות איבר אי-זוגי אחד. זה בדיוק מה שמסנן את שורה ארבע.",
      do=hide("p-code-h3", "p-code-h4", "p-code-h5") + show("p-code-h7")),
    P("את השורה מקצים בדיוק בגודל מספר האי-זוגיים, ומעתיקים אותם לפי הסדר.",
      do=hide("p-code-h7") + show("p-code-h9", "p-code-h12", "p-m-row0")),
    P("בשורה אפס יש שני אי-זוגיים: שלוש עשרה ושלושים ושלוש.", do=show("p-m-hr0")),
    P("בשורה שתיים ארבעה, ובשורה שלוש שישה. אלה גם הערכים של מערך הגדלים: שתיים, ארבע, שש.",
      do=hide("p-m-hr0") + show("p-m-row1", "p-m-row2", "p-s")),
    P(f"שימו לב לסוגריים: {cc('(*S)[*prows]')}. קודם מגיעים למערך של הקורא, ורק אז לאינדקס.",
      say="שימו לב לסוגריים: בסוגריים כוכבית אֶס, ואז האינדקס. קודם מגיעים למערך של הקורא, ורק אז לאינדקס.",
      do=hide("p-code-h9", "p-code-h12") + show("p-code-h13", "p-code-h14")),
    P("ועוד דבר: בדקנו אי-זוגיות עם שונה מאפס, ולא עם שווה אחת. אצל מספר שלילי אי-זוגי, השארית היא מינוס אחת.",
      do=hide("p-code-h13", "p-code-h14") + show("p-code-h11", "p-t"), hold=0.4),
], stage='<div class="d2-row">' + wc.code("p-code", ROWC, size=21)
         + '<div class="d2-stack">' + d2.matrix("p-m", BROWS, name="B", build=True, maxw=560)
         + '<div class="h" id="p-s">' + d2.arr("p-sa", [2, 4, 6], name="S", maxw=380) + '</div></div></div>',
   panel=st.card("p-t", "trap", f"⚠️ אי-זוגי: {cc('x % 2 != 0')}, לא {cc('x % 2 == 1')} (שליליים)"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מטריצה סטטית היא בלוק אחד, ושורה בה מחושבת לפי מספר העמודות.", do=show("r-1")),
    P(f"לכן {cc('int A[][N]')} ו-{cc('int **')} הם טיפוסים שונים, ולא מעבירים אחד במקום השני.",
      say="לכן אִינְט אֵי עם עמודות אֶן, ואִינְט כוכבית כוכבית, הם טיפוסים שונים, ולא מעבירים אחד במקום השני.", do=show("r-2")),
    P("כדי להעתיק: מקצים מטריצה דינמית חדשה, ומעתיקים תא אחרי תא.", do=show("r-3")),
    P("ובשאלה עם סינון: סופרים קודם, ומקצים כל שורה בגודל המדויק. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="d2-stack">' + wc.code("r-code", TODYN, size=24) + '</div>',
   panel=st.card("r-1", "rule", "🔑 סטטית: בלוק אחד, שורה מחושבת")
         + st.card("r-2", "rule", f"🔑 {cc('int A[][N]')} ≠ {cc('int **')}")
         + st.card("r-3", "rule", f"🔑 {cc('B[i][j] = A[i][j]')} למטריצה חדשה")
         + st.card("r-4", "trap", "⚠️ סופרים לפני שמקצים שורה"))

VIDEO = Video("D04", "dyn_2d", "מטריצה סטטית לדינמית", [title, mem, copy, exam1, exam2, recap], bank={"19B-A-Q3": None})
