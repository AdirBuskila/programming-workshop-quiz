# -*- coding: utf-8 -*-
"""D05 · מערך משונן: משולשים — video script (build: tools/video/vid.py D05).

Source: courses/dyn_2d/C05.js (lesson + goal). Exam anchor: 19B-B-Q3 (an array split into runs of even / odd
numbers; row i of the jagged B is run i; sizes S and the row count by reference), an open question (bank key None)
that no guided quiz uses. Solved on the exam's own example (13 numbers -> 5 runs, S = 2 3 3 1 4): the counting pass
first, then rows of exactly S[j] cells; traps: S[0] starts at 1, compare parities and not values.
Avoided on purpose: every C05 quiz case (the 6x6 lower-triangle count 21; the strict-upper lengths 3 2 1 0 of a 4x4;
A[1][3] -> up[1][1]; the i + 1 blank as a question; the up[i][j] bug). Worked examples: the lower triangle of a new
4x4 matrix (lengths 1 2 3 4, 10 cells), and the upper triangle WITH the diagonal (lengths n - i, A[i][j] -> up[i][j - i],
shown on A[2][3] -> up[2][1]), which is not the strict triangle the quiz asks about.
Every value is computed here and checked by compiling the C with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_dyn_2d as d2
from w_code import cc

# ---------------------------------------------------------------- data (verified)
A4 = [[7, 2, 5, 1], [4, 8, 3, 6], [9, 1, 6, 2], [5, 3, 8, 4]]
n = len(A4)
LOW = [A4[i][:i + 1] for i in range(n)]
assert [len(rw) for rw in LOW] == [1, 2, 3, 4] and sum(map(len, LOW)) == n * (n + 1) // 2 == 10
UP = [A4[i][i:] for i in range(n)]
assert [len(rw) for rw in UP] == [4, 3, 2, 1] and A4[2][3] == UP[2][3 - 2] == 2
LOWC = """#define N 4
int **lower(int A[][N], int n)
{
    int i, j;
    int **low = (int **)calloc(n, sizeof(int *));
    for (i = 0; i < n; i++)
    {
        low[i] = (int *)calloc(i + 1, sizeof(int));
        for (j = 0; j <= i; j++)
            low[i][j] = A[i][j];
    }
    return low;
}"""
UPC = """up[i] = (int *)calloc(n - i, sizeof(int));
for (j = i; j < n; j++)
    up[i][j - i] = A[i][j];"""
init = ", ".join("{" + ", ".join(map(str, rw)) + "}" for rw in A4)
r = wc.c_run(d2.c_main(LOWC + "\n", f"    int A[N][N] = {{{init}}}, i, j;\n    int **low = lower(A, N);\n"
                       '    for (i = 0; i < N; i++) for (j = 0; j <= i; j++) printf("%d ", low[i][j]);\n'
                       '    int *up = (int *)calloc(N - 2, sizeof(int));\n'
                       '    for (j = 2; j < N; j++) up[j - 2] = A[2][j];\n    printf("| %d", up[1]);'))
assert r is None or r.split() == [str(v) for rw in LOW for v in rw] + ["|", "2"]

# exam 19B-B-Q3
Q = BANK["19B-B-Q3"]
assert "3 7 20 12 6 9 13 1 2 7 55 31 9" in Q["question"] and "correctId" not in Q
A = [3, 7, 20, 12, 6, 9, 13, 1, 2, 7, 55, 31, 9]
runs = [[A[0]]]
for x in A[1:]:
    if x % 2 == runs[-1][-1] % 2:
        runs[-1].append(x)
    else:
        runs.append([x])
S = [len(rw) for rw in runs]
assert S == [2, 3, 3, 1, 4] and len(runs) == 5 and sum(S) == len(A)
assert runs == [[3, 7], [20, 12, 6], [9, 13, 1], [2], [7, 55, 31, 9]]
SOL = Q["solution"].replace(" ", "")
assert "(*S)[0]=1;" in SOL and "B[j]=(int*)calloc((*S)[j],sizeof(int));" in SOL
CNT = """*S = (int *)calloc(n, sizeof(int));
(*S)[0] = 1;
for (i = 1; i < n; i++)
    if (A[i] % 2 == A[i - 1] % 2)
        (*S)[j]++;
    else
        (*S)[++j] = 1;
*prows = j + 1;"""
FILL = """B = (int **)calloc(*prows, sizeof(int *));
for (i = 0, j = 0; j < *prows; j++)
{
    B[j] = (int *)calloc((*S)[j], sizeof(int));
    for (k = 0; k < (*S)[j]; k++)
        B[j][k] = A[i++];
}"""
FUNC = ("int **runs(int *A, int n, int **S, int *prows)\n{\n    int i, j = 0, k, **B;\n"
        + "\n".join("    " + ln for ln in (CNT + "\n" + FILL).split("\n")) + "\n    return B;\n}\n")
r = wc.c_run(d2.c_main(FUNC, f"    int A[] = {{{', '.join(map(str, A))}}}, *S, m, i, k;\n"
                       f"    int **B = runs(A, {len(A)}, &S, &m);\n    printf(\"%d |\", m);\n"
                       '    for (i = 0; i < m; i++) { printf(" %d:", S[i]); for (k = 0; k < S[i]; k++) printf(" %d", B[i][k]); }'))
assert r is None or r == "5 | 2: 3 7 3: 20 12 6 3: 9 13 1 1: 2 4: 7 55 31 9"
BREAK = [2, 5, 8, 9]                                   # index where each new run starts (after the first)
assert [sum(S[:k + 1]) for k in range(4)] == BREAK

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נבנה מערך משונן: מטריצה דינמית שהשורות שלה באורכים שונים.", hold=0.2),
    P("נקצה משולשים, נחשב אורכים ואינדקסים, ונפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">D05 · מערכים דינמיים ודו-ממדיים</div><h1>מערך משונן: משולשים</h1>'
         '<p>להקצות משולש עם שורות באורכים שונים, ולחשב אורכי שורות ואינדקסים.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("כל שורה במטריצה דינמית מוקצית לחוד. אז אין שום חובה שכולן יהיו באותו אורך.", do=show("j1")),
    P("מטריצה כזאת נקראת מערך משונן. כאן, שורה אפס עם תא אחד, ושורה שלוש עם ארבעה.",
      do=show("j1-hr0", "j1-hr3")),
    P("למה זה טוב? כשצריך רק חלק מהמטריצה, כמו משולש, לא מבזבזים מקום על תאים ריקים.",
      do=hide("j1-hr0", "j1-hr3") + show("i-c1")),
    P("אבל יש מחיר: את האורך של כל שורה צריך לדעת. הוא לא כתוב בשום מקום בתוך השורה עצמה.", do=show("i-t"), hold=0.4),
], stage='<div class="d2-stack">' + d2.matrix("j1", LOW, name="low", hidden=True) + '</div>',
   panel=st.card("i-c1", "ex", "משולש 4 שורות: 10 תאים במקום 16")
         + st.card("i-t", "trap", "⚠️ אורך השורה לא שמור בשורה: חייבים לחשב או לשמור אותו"))

lower = Scene("lower", "משולש תחתון", [
    P("נבנה את המשולש התחתון של המטריצה הזאת, כולל האלכסון.", do=show("l-g")),
    P("בשורה אפס יש איבר אחד: שבע. בשורה אחת שניים: ארבע ושמונה.",
      do=show("l-g-hc0_0", "l-g-hc1_0", "l-g-hc1_1")),
    P("ובאופן כללי, שורה אַיי מכילה את העמודות מאפס עד אַיי. כלומר אַיי ועוד אחד איברים.",
      do=show("l-g-hc2_0", "l-g-hc2_1", "l-g-hc2_2", "l-g-hc3_0", "l-g-hc3_1", "l-g-hc3_2", "l-g-hc3_3", "l-c1")),
    P("בקוד, זה הגודל שמבקשים בהקצאה של כל שורה.", do=show("l-code", "l-code-h8")),
    P("והלולאה הפנימית רצה עד אַיי, כולל, ומעתיקה מאותו אינדקס בדיוק.",
      do=hide("l-code-h8") + show("l-code-h9", "l-code-h10")),
    P("סך הכל אחת ועוד שתיים ועוד שלוש ועוד ארבע: עשרה תאים. באופן כללי, אֶן כפול אֶן ועוד אחת, חלקי שתיים.",
      do=hide("l-code-h9", "l-code-h10") + show("l-c2"), hold=0.4),
], stage='<div class="d2-row">' + wc.code("l-code", LOWC, size=20).replace('class="code ', 'class="code h ', 1)
         + d2.grid("l-g", A4, hidden=True) + '</div>',
   panel=st.card("l-c1", "rule", "🔑 משולש תחתון: שורה $i$ באורך $i+1$")
         + st.card("l-c2", "ex", "סך הכל: $\\frac{n(n+1)}{2}$ = 10"))

upper = Scene("upper", "אינדקס מקור ויעד", [
    P("ועכשיו המשולש העליון, הפעם גם הוא עם האלכסון. כאן שורה אַיי מתחילה בעמודה אַיי.", do=show("u-g")),
    P("לכן האורך שלה הוא אֶן פחות אַיי: ארבע, שלוש, שתיים, אחת.",
      do=show("u-g-hc0_0", "u-g-hc1_1", "u-g-hc2_2", "u-g-hc3_3", "u-m", "u-c1")),
    P("אבל כל שורה מתחילה באינדקס אפס. אז עמודה אַיי במקור נכנסת לתא אפס ביעד.", do=hide("u-g-hc0_0", "u-g-hc1_1", "u-g-hc3_3")),
    P("ההזזה היא בדיוק אַיי. האיבר בעמודה גֵ'יי נשמר בתא גֵ'יי פחות אַיי.", do=show("u-code", "u-code-h3", "u-c2")),
    P("למשל בשורה שתיים: עמודה שלוש במקור נכנסת לתא שלוש פחות שתיים, כלומר תא אחת. הערך שתיים.",
      do=hide("u-g-hc2_2") + show("u-g-hc2_3", "u-m-hc2_1"), hold=0.3),
    P("מי שכותב גֵ'יי בלי ההזזה, כותב מחוץ לשורה הקצרה. לכן לפני כל קוד: כותבים אורך שורה ונוסחת אינדקס.",
      do=hide("u-code-h3") + show("u-t"), hold=0.4),
], stage='<div class="d2-row"><div class="d2-stack">' + d2.grid("u-g", A4, hidden=True, maxw=380)
         + '<div id="u-codew">' + wc.code("u-code", UPC, size=20).replace('class="code ', 'class="code h ', 1) + '</div></div>'
         + d2.matrix("u-m", UP, name="up", hidden=True, maxw=560) + '</div>',
   panel=st.card("u-c1", "rule", "🔑 משולש עליון עם האלכסון: שורה $i$ באורך $n-i$")
         + st.card("u-c2", "ex", f"{cc('A[i][j]')} → {cc('up[i][j - i]')}")
         + st.card("u-t", "trap", f"⚠️ {cc('up[i][j]')}: חריגה מהשורה"))

exam1 = Scene("exam1", "שאלה ממבחן", [
    P("שאלה ממבחן. נתון מערך של מספרים שלמים. מחלקים אותו לרצפים: רצף של זוגיים, רצף של אי-זוגיים, וחוזר חלילה.",
      do=show("q-a")),
    P("כל רצף הופך לשורה במערך דו-ממדי דינמי. ואת מערך הגדלים ומספר השורות מחזירים דרך פרמטרים."),
    P("הבעיה: אורך כל שורה לא ידוע מראש. לכן עוברים קודם על המערך, וסופרים.", do=show("q-t1")),
    P("שלוש ושבע אי-זוגיים. ואז עשרים זוגי: הזוגיות השתנתה, ורצף חדש מתחיל.", do=show("q-a-hc2", "q-s-v0")),
    P("עשרים, שתים עשרה ושש. ואז תשע, ושוב רצף חדש.", do=hide("q-a-hc2") + show("q-a-hc5", "q-s-v1")),
    P("תשע, שלוש עשרה ואחת. ואחריהם שתיים לבד, ובסוף ארבעה אי-זוגיים.",
      do=hide("q-a-hc5") + show("q-a-hc8", "q-a-hc9", "q-s-v2", "q-s-v3", "q-s-v4")),
    P("חמישה רצפים, ומערך הגדלים: שתיים, שלוש, שלוש, אחת, ארבע. עכשיו אפשר להקצות.",
      do=hide("q-a-hc8", "q-a-hc9") + show("q-c1"), hold=0.3),
], stage='<div class="d2-stack">' + d2.arr("q-a", A, name="A", cw=64, hidden=True)
         + d2.arr("q-s", S, name="S", vals_hidden=True, maxw=500) + '</div>',
   panel=f'<div class="qstem"><span class="qid">{Q["id"]}</span>כל רצף של זוגיים או של אי-זוגיים ב-{cc("A")} '
         'הופך לשורה ב-<code>B</code>.</div>'
         + st.card("q-t1", "rule", "🔑 אורכים לא ידועים? קודם סופרים, אחר כך מקצים")
         + st.card("q-c1", "ex", f"{cc('*prows')} = 5 · {cc('S')} = 2 3 3 1 4"))

exam2 = Scene("exam2", "הקוד", [
    P("הקוד של שלב הספירה. מערך הגדלים מוקצה בגודל אֶן, כי יותר רצפים מזה אין.", do=show("c1", "c1-h1")),
    P("הרצף הראשון מתחיל עם איבר אחד, ולכן הגודל שלו מתחיל באחת, לא באפס.", do=hide("c1-h1") + show("c1-h2", "x-t1")),
    P("בכל איבר משווים את הזוגיות שלו לזוגיות של הקודם: אותה זוגיות, הרצף גדל. אחרת, רצף חדש.",
      do=hide("c1-h2") + show("c1-h4", "c1-h5", "c1-h7")),
    P("משווים שאריות, לא ערכים. עשרים ושתים עשרה שונים, אבל באותו רצף.", do=show("x-t2")),
    P("שלב שני: מקצים את מערך השורות, וכל שורה בדיוק בגודל שלה מתוך מערך הגדלים.",
      do=hide("c1-h4", "c1-h5", "c1-h7", "c1") + show("c2", "c2-h4", "m-outer", "m-row0", "m-row1", "m-row2", "m-row3", "m-row4")),
    P(f"ומעתיקים לפי הסדר, עם אינדקס אחד שרק מתקדם על המערך: {cc('A[i++]')}.",
      say="ומעתיקים לפי הסדר, עם אינדקס אחד שרק מתקדם על המערך: אֵי באינדקס אַיי פלוס פלוס.",
      do=hide("c2-h4") + show("c2-h6")),
    P("והערה מהפתרון: אצל מספרים שליליים השארית יוצאת מינוס אחת. אם יש שליליים, בודקים זוגיות בצורה שלא תלויה בסימן.",
      do=hide("c2-h6") + show("x-t3"), hold=0.4),
], stage='<div class="d2-row"><div class="d2-stack">'
         + wc.code("c1", CNT, size=21) + wc.code("c2", FILL, size=21).replace('class="code ', 'class="code h ', 1)
         + '</div>' + d2.matrix("m", runs, name="B", build=True, maxw=480) + '</div>',
   panel=st.card("x-t1", "trap", f"⚠️ {cc('(*S)[0] = 1')}: לרצף הראשון יש כבר איבר")
         + st.card("x-t2", "trap", f"⚠️ משווים {cc('% 2')}, לא את הערכים")
         + st.card("x-t3", "plain", f"שליליים: {cc('-3 % 2')} הוא {cc('-1')}"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: במערך משונן כל שורה מוקצית באורך משלה.", do=show("r-1")),
    P("במשולש תחתון שורה אַיי באורך אַיי ועוד אחד. במשולש עליון עם האלכסון, אֶן פחות אַיי, והאינדקס זז באַיי.",
      do=show("r-2")),
    P("וכשהאורכים תלויים בנתונים: סופרים קודם, שומרים במערך גדלים, ורק אז מקצים. נתראה בשלב הבא.",
      do=show("r-3"), hold=0.6),
], stage='<div class="d2-stack">' + d2.matrix("r-m", LOW, name="low") + '</div>',
   panel=st.card("r-1", "rule", "🔑 שורה = הקצאה באורך משלה")
         + st.card("r-2", "rule", f"🔑 תחתון: $i+1$ · עליון: $n-i$, {cc('up[i][j - i]')}")
         + st.card("r-3", "rule", "🔑 סופרים → מערך גדלים → מקצים"))

VIDEO = Video("D05", "dyn_2d", "מערך משונן: משולשים", [title, idea, lower, upper, exam1, exam2, recap],
              bank={"19B-B-Q3": None})
