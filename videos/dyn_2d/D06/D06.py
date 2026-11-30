# -*- coding: utf-8 -*-
"""D06 · החזרה by reference: ***out ו-*size — video script (build: tools/video/vid.py D06).

Source: courses/dyn_2d/C06.js (lesson + goal). Exam anchor: 20B-A-Q1 (reverse the row order of a jagged dynamic
array and its SIZE array, in time independent of the row sizes, for any element type), an open question (bank key
None) that no guided quiz uses. Solved on the exam's own example (SIZE 4 5 2 3 -> 3 2 5 4): swap the row POINTERS
through void ** (writing through the address, as in this level), not the contents; traps: copying the elements
(time depends on the row sizes, and arrays are not allowed) and looping over all n rows (every pair swapped twice).
Avoided on purpose: every C06 quiz case (the *out = low blank of low_triangle; fill() printing a[2] and c; evens()
on {3, 4, 8, 5, 6} printing 3; the order task of evens; the evens(A, 5, &a, &c) call as a question). Worked
example: a new function big() that returns the numbers above 10 of {12, 5, 30, 7, 18, 4} through int **res and
int *len, with the caller's picture (r, c) and the parentheses (*res)[k], (*len)++.
Every value is computed here and checked by compiling the C with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_dyn_2d as d2
from w_code import cc

# ---------------------------------------------------------------- data (verified)
A = [12, 5, 30, 7, 18, 4]
OUT = [x for x in A if x > 10]
assert OUT == [12, 30, 18]
BIG = """void big(int *A, int n, int **res, int *len)
{
    int i, k = 0;
    *len = 0;
    for (i = 0; i < n; i++)
        if (A[i] > 10)
            (*len)++;
    *res = (int *)calloc(*len, sizeof(int));
    for (i = 0; i < n; i++)
        if (A[i] > 10)
            (*res)[k++] = A[i];
}"""
CALL = "int *r;\nint c;\nbig(A, 6, &r, &c);"
r = wc.c_run(d2.c_main(BIG + "\n", f"    int A[] = {{{', '.join(map(str, A))}}};\n    int *r;\n    int c;\n"
                       '    big(A, 6, &r, &c);\n    printf("%d %d %d %d", c, r[0], r[1], r[2]);'))
assert r is None or r.split() == [str(len(OUT))] + [str(v) for v in OUT]

# exam 20B-A-Q1
Q = BANK["20B-A-Q1"]
assert "SIZE" in Q["question"] and "correctId" not in Q
ROWS = [[5, 12, 6, 9], [0, 3, 1, 29, 101], [13, 14], [2, 20, 4]]
SIZE = [len(rw) for rw in ROWS]
assert SIZE == [4, 5, 2, 3] and "4, 5, 2, 3" in Q["question"] and "3, 2, 5, 4" in Q["question"]
REV, SREV = ROWS[::-1], SIZE[::-1]
assert SREV == [3, 2, 5, 4]
SOL = Q["solution"]
assert "void point_swap(void **p, void **q)" in SOL and "row1<row2" in SOL.replace(" ", "")
PSWAP = """void point_swap(void **p, void **q)
{
    void *temp = *p;
    *p = *q;
    *q = temp;
}"""
REVC = """void row_reverse(void **A, int n, int *SIZE)
{
    int row1, row2;
    for (row1 = 0, row2 = n - 1; row1 < row2; row1++, row2--)
    {
        point_swap(A + row1, A + row2);
        swap(SIZE + row1, SIZE + row2);
    }
}"""
SWAPI = "void swap(int *p, int *q) { int t = *p; *p = *q; *q = t; }\n"
rows_c = "".join(f"    int r{i}[] = {{{', '.join(map(str, rw))}}};\n" for i, rw in enumerate(ROWS))
r = wc.c_run(d2.c_main(PSWAP + "\n" + SWAPI + REVC + "\n",
                       rows_c + "    int *A[4] = {r0, r1, r2, r3}, SIZE[4] = {4, 5, 2, 3}, i, j;\n"
                       "    row_reverse((void **)A, 4, SIZE);\n"
                       '    for (i = 0; i < 4; i++) { printf("%d:", SIZE[i]); for (j = 0; j < SIZE[i]; j++) printf(" %d", A[i][j]); printf(" "); }\n'
                       '    printf("| %d", A[0] == r3);'))
assert r is None or r == "3: 2 20 4 2: 13 14 5: 0 3 1 29 101 4: 5 12 6 9 | 1"
SWAPS = sum(1 for a, b in zip(range(4), range(3, -1, -1)) if a < b)
assert SWAPS == 2

RES, LEN, RR, CC = "רֶס", "לֶן", "אָר", "סִי"
SAYC = {"res": RES, "len": LEN, "k": "קֵיי", "r": RR, "c": CC}

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נחזיר מפונקציה שני דברים: מערך חדש, וגם את הגודל שלו.", hold=0.2),
    P("נראה איך כותבים דרך כתובות, למה הסוגריים חשובים, ונפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">D06 · מערכים דינמיים ודו-ממדיים</div><h1>החזרה by reference</h1>'
         '<p>להחזיר מערך או מטריצה וגם גודל דרך פרמטרים, עם הכתובות והסוגריים הנכונים.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("ריטרן מחזיר דבר אחד בלבד. אבל פונקציה שמסננת מערך צריכה להחזיר שניים: את המערך החדש, ואת האורך שלו.",
      do=show("i-c1")),
    P("הפתרון: הקורא שולח את הכתובות של המשתנים שלו, והפונקציה כותבת דרכן.", do=show("i-call")),
    P(f"המשתנה {cc('r')} הוא מצביע, אז הכתובת שלו היא מצביע למצביע. {cc('c')} הוא מספר, והכתובת שלו מצביע למספר.",
      say=f"המשתנה {RR} הוא מצביע, אז הכתובת שלו היא מצביע למצביע. {CC} הוא מספר, והכתובת שלו מצביע למספר.",
      do=show("i-c2")),
    P("זה הכלל: כדי להחזיר משהו מטיפוס כלשהו, הפרמטר הוא מצביע לאותו טיפוס, עם כוכבית אחת יותר.",
      do=show("i-r")),
    P("ולכן מטריצה, שהיא כבר שתי כוכביות, מוחזרת דרך פרמטר עם שלוש כוכביות.", do=show("i-c3"), hold=0.4),
], stage='<div class="d2-stack"><div id="i-call" class="h">' + wc.code("i-code", CALL, size=36) + '</div></div>',
   panel=st.card("i-c1", "plain", "מערך חדש <b>וגם</b> אורך: שני ערכים")
         + st.card("i-c2", "ex", f"{cc('&r')}: {cc('int **')} · {cc('&c')}: {cc('int *')}")
         + st.card("i-r", "rule", f"🔑 מחזירים {cc('T')} דרך פרמטר {cc('T *p')}<br>וכותבים {cc('*p = ...')}")
         + st.card("i-c3", "ex", f"מטריצה {cc('int **')} → פרמטר {cc('int ***out')}"))

walk = Scene("walk", "צעד אחר צעד", [
    P("נריץ את הפונקציה, שמחזירה את המספרים שגדולים מעשר.", do=show("w-code", "w")),
    P(f"בתוך הפונקציה, {cc('res')} מצביע על {cc('r')} של הקורא, ו-{cc('len')} מצביע על {cc('c')}.",
      say=f"בתוך הפונקציה, {RES} מצביע על {RR} של הקורא, ו{LEN} מצביע על {CC}.", do=show("w-res-p", "w-len-p")),
    P(f"שורה ראשונה: {cc('*len = 0')}. הכוכבית הולכת לפי החץ, והאפס נכתב לתוך {cc('c')}.",
      say=f"שורה ראשונה: כוכבית {LEN} שווה אפס. הכוכבית הולכת לפי החץ, והאפס נכתב לתוך {CC}.",
      do=show("w-code-h4", "w-h-c") + hide("w-c-v0") + show("w-c-v1")),
    P("הלולאה סופרת: שתים עשרה, שלושים ושמונה עשרה גדולים מעשר. המונה של הקורא עולה לשלוש.",
      do=hide("w-code-h4", "w-c-v1") + show("w-code-h7", "w-c-v4")),
    P(f"רק עכשיו מקצים, בדיוק שלושה תאים, ואת הכתובת כותבים לתוך {cc('r')} דרך {cc('*res')}.",
      say=f"רק עכשיו מקצים, בדיוק שלושה תאים, ואת הכתובת כותבים לתוך {RR} דרך כוכבית {RES}.",
      do=hide("w-code-h7", "w-h-c", "w-r-v0") + show("w-code-h8", "w-h-r", "w-r-v1", "w-arr")),
    P("הלולאה השנייה ממלאת את המערך החדש.",
      do=hide("w-code-h8", "w-h-r") + show("w-code-h11", "w-av0", "w-av1", "w-av2")),
    P(f"כשהפונקציה חוזרת, {cc('res')} ו-{cc('len')} נעלמים. אבל {cc('r')} ו-{cc('c')} כבר מחזיקים את התוצאה.",
      say=f"כשהפונקציה חוזרת, {RES} ו{LEN} נעלמים. אבל {RR} ו{CC} של הקורא כבר מחזיקים את התוצאה.",
      do=hide("w-code-h11", "w-res-p", "w-len-p"), hold=0.4),
], panel=wc.code("w-code", BIG, size=19).replace('class="code ', 'class="code h ', 1),
   stage='<div class="d2-stack">' + d2.byref("w", [("r", ["?", "->"]), ("c", ["?", "0", "1", "2", "3"])], [("res", "r"), ("len", "c")], "big",
                    array=OUT, arr_from="r", maxw=1000, hidden=True) + '</div>')

parens = Scene("parens", "הסוגריים", [
    P("שתי טעויות סוגריים חוזרות בכל מבחן. הראשונה בשורת הספירה.", do=show("p-1")),
    P(f"{cc('(*len)++')}: קודם הולכים לפי החץ, ואז מגדילים את המונה של הקורא. זה מה שרצינו.",
      say=f"{LEN} בסוגריים עם כוכבית, ואז פלוס פלוס: קודם הולכים לפי החץ, ואז מגדילים את המונה של הקורא. זה מה שרצינו.",
      do=show("p-ok1")),
    P(f"בלי הסוגריים, {cc('*len++')} מקדם את המצביע עצמו, והמונה לא משתנה בכלל.",
      say=f"בלי הסוגריים, כוכבית {LEN} פלוס פלוס מקדם את המצביע עצמו, והמונה לא משתנה בכלל.", do=show("p-x1")),
    P("השנייה בשורת המילוי.", do=show("p-2")),
    P(f"{cc('(*res)[k]')}: קודם מגיעים למערך של הקורא, ואז לתא קֵיי שלו.",
      say=f"{RES} בסוגריים עם כוכבית, ואז קֵיי: קודם מגיעים למערך של הקורא, ואז לתא קֵיי שלו.", do=show("p-ok2")),
    P(f"בלי הסוגריים, {cc('*res[k]')} פירושו לקפוץ קֵיי מקומות מהכתובת של {cc('r')}, למשהו שבכלל לא קיים.",
      say=f"בלי הסוגריים, כוכבית {RES} קֵיי פירושו לקפוץ קֵיי מקומות מהכתובת של {RR}, למשהו שבכלל לא קיים.",
      do=show("p-x2")),
    P(f"ועוד מלכודת: {cc('res = ...')} בלי כוכבית משנה רק עותק מקומי. הקורא לא יקבל כלום.",
      say=f"ועוד מלכודת: {RES} שווה, בלי כוכבית, משנה רק עותק מקומי. הקורא לא יקבל כלום.", do=show("p-t"), hold=0.4),
], stage='<div class="d2-stack">' + st.card("p-1", "plain", f"ספירה: {cc('(*len)++')}")
         + st.card("p-ok1", "rule", f"✓ {cc('(*len)++')}: המונה של הקורא עולה")
         + st.card("p-x1", "trap", f"✗ {cc('*len++')}: המצביע זז, המונה לא")
         + st.card("p-2", "plain", f"מילוי: {cc('(*res)[k]')}")
         + st.card("p-ok2", "rule", f"✓ {cc('(*res)[k]')}: תא {cc('k')} במערך של הקורא")
         + st.card("p-x2", "trap", f"✗ {cc('*res[k]')} = {cc('*(res[k])')}: מחוץ לכל דבר") + '</div>',
   panel=st.card("p-t", "trap", f"⚠️ {cc('res = ...')} (בלי כוכבית): רק עותק מקומי משתנה"))

exam1 = Scene("exam1", "שאלה ממבחן", [
    P("שאלה ממבחן. נתון מערך משונן, ומערך גדלים בשם סַייז. צריך להפוך את סדר השורות.", do=show("q1")),
    P("שורה אפס מתחלפת עם האחרונה, שורה אחת עם הלפני אחרונה, וכן הלאה."),
    P("והתנאים: זמן הריצה לא תלוי באורכי השורות, ואסור מערכי עזר. וגם הפונקציה צריכה לעבוד לכל טיפוס איברים.",
      do=show("q-c1")),
    P("הרעיון: לא מעתיקים איברים בכלל. מחליפים רק את המצביעים במערך המצביעים.",
      do=show("q1-hp0", "q1-hp3")),
    P("החלפה של שני מצביעים לוקחת אותו זמן, אם השורה ארוכה או קצרה.", do=hide("q1") + show("q2", "q2-hp0", "q2-hp3")),
    P("ומערך הגדלים עובר בדיוק אותן החלפות: ארבע, חמש, שתיים, שלוש הופך לשלוש, שתיים, חמש, ארבע.",
      do=hide("q2-hp0", "q2-hp3") + show("q2-hs", "q-c2"), hold=0.3),
], stage='<div class="d2-stack"><div class="swap" style="--swap-h:500px">'
         f'<div>{d2.matrix("q1", ROWS, name="A", hidden=True, maxw=760)}</div>'
         f'<div>{d2.matrix("q2", REV, name="A", hidden=True, maxw=760)}</div></div>'
         + '<div id="q2-hs" class="h">' + d2.arr("q-s", SREV, name="SIZE", maxw=520) + '</div></div>',
   panel=f'<div class="qstem"><span class="qid">{Q["id"]}</span>להפוך את סדר השורות של {cc("A")} ולעדכן את {cc("SIZE")}.</div>'
         + st.card("q-c1", "plain", "זמן לא תלוי באורכי השורות · בלי מערכי עזר · כל טיפוס")
         + st.card("q-c2", "ex", f"{cc('SIZE')}: 4 5 2 3 → 3 2 5 4"))

exam2 = Scene("exam2", "הקוד", [
    P("בשביל זה כותבים פונקציית החלפה, שמקבלת את הכתובות של שני תאים במערך המצביעים.", do=show("x1")),
    P("בדיוק כמו קודם: כדי לשנות מצביע אצל מישהו אחר, צריך את הכתובת שלו. לכן מצביע למצביע.", do=show("x1-h1")),
    P("והטיפוס הוא וויד כוכבית: מצביע כללי. כך הפונקציה מחליפה שורות של כל טיפוס.", do=show("x-c1")),
    P("הלולאה מתקדמת משני הקצוות פנימה, ונעצרת כשהם נפגשים. בארבע שורות: שתי החלפות.",
      do=hide("x1-h1") + show("x2", "x2-h4")),
    P("ומחליפים גם את הגדלים, כדי שכל שורה תישאר עם האורך הנכון שלה.", do=hide("x2-h4") + show("x2-h6", "x2-h7")),
    P("והמלכודת: לולאה שרצה על כל השורות, ולא רק עד האמצע.", do=hide("x2-h6", "x2-h7") + show("x2-h4", "x-t1")),
    P("כל זוג מוחלף פעמיים, והמערך חוזר בדיוק למצב ההתחלתי. ומי שמעתיק איברים, מפר את דרישת הזמן.",
      do=show("x-t2"), hold=0.4),
], stage='<div class="d2-stack">' + wc.code("x1", PSWAP, size=24).replace('class="code ', 'class="code h ', 1)
         + wc.code("x2", REVC, size=24).replace('class="code ', 'class="code h ', 1) + '</div>',
   panel=st.card("x-c1", "rule", f"🔑 {cc('void **')}: כתובת של מצביע מכל טיפוס")
         + st.card("x-t1", "trap", "⚠️ לולאה על כל n: כל זוג מוחלף פעמיים")
         + st.card("x-t2", "trap", "⚠️ העתקת איברים: הזמן תלוי באורכים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כדי להחזיר ערך דרך פרמטר, הקורא שולח כתובת, והפונקציה כותבת דרך כוכבית.", do=show("r-1")),
    P("מערך מוחזר דרך שתי כוכביות, ומטריצה דרך שלוש.", do=show("r-2")),
    P("ובסוגריים: כוכבית לפני פלוס פלוס, וכוכבית לפני האינדקס.", do=show("r-3")),
    P("ובמטריצה, להזיז שורה שלמה זה רק להזיז מצביע. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="d2-stack">' + wc.code("r-code", CALL, size=36) + '</div>',
   panel=st.card("r-1", "rule", f"🔑 {cc('&x')} בקריאה, {cc('*p = ...')} בפונקציה")
         + st.card("r-2", "rule", f"🔑 מערך: {cc('int **out')}<br>מטריצה: {cc('int ***out')}")
         + st.card("r-3", "trap", f"⚠️ {cc('(*len)++')} · {cc('(*res)[k]')}")
         + st.card("r-4", "rule", "🔑 החלפת שורות = החלפת מצביעים"))

VIDEO = Video("D06", "dyn_2d", "החזרה by reference: ***out ו-*size", [title, idea, walk, parens, exam1, exam2, recap],
              bank={"20B-A-Q1": None})
