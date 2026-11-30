# -*- coding: utf-8 -*-
"""D08 · אלוף: שאלות אמיתיות ממבחנים — boss walkthrough (build: tools/video/vid.py D08).

Source: courses/dyn_2d/C08.js (boss: true; lesson = the common skeleton). Exam anchors, none used by any quiz:
  19S-A-Q3  two jagged arrays A, B with size arrays SA, SB -> C[i][j] = A[i][j] + B[i][j], |C[i]| = min(SA[i], SB[i]),
            the size array SC by reference. Solved on the exam's own example (SC = 2 3 4); traps: max / SA[i] instead
            of the minimum, SC[i] instead of (*SC)[i].
  22B-B-Q2  indirect friends in a symmetric 0/1 dynamic matrix: an array of struct pairs, its size by reference,
            an upper bound (N*N - N) / 2 and realloc to the real count. Solved on the exam's own 8x8 example:
            {1,4} (via 2) and the total of 15 pairs (computed here); traps: direct friends, a pair counted twice.
Avoided on purpose: the boss quiz items 24B-B-Q2 (frame), 24B-A-Q2 (divNumbers), 25B-A-Q2 / 25B-B-Q2 (triangles),
23B-A-Q2 (sorted rows/cols) and their content; 19B-A-Q3 / 19B-B-Q3 / 20B-A-Q1 are the anchors of D04-D06.
Every value is computed here and checked by compiling the C with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_dyn_2d as d2
from w_code import cc

# ---------------------------------------------------------------- 19S-A-Q3 (verified)
Q1 = BANK["19S-A-Q3"]
assert "correctId" not in Q1 and "SC" in Q1["question"]
A = [[13, 33], [15, 17, 19, 21], [41, 43, 53, 41, 17, 15]]
B = [[20, 19, 56], [44, 11, 39], [55, 50, 27, 14]]
SA, SB = [len(x) for x in A], [len(x) for x in B]
assert SA == [2, 4, 6] and SB == [3, 3, 4]
SC = [min(a, b) for a, b in zip(SA, SB)]
C = [[A[i][j] + B[i][j] for j in range(SC[i])] for i in range(3)]
assert SC == [2, 3, 4] and C == [[33, 52], [59, 28, 58], [96, 93, 80, 55]]
for rw in A + B + C:
    assert " ".join(map(str, rw)) in Q1["question"]
SUMC = """int **sum2(int **A, int *SA, int **B, int *SB, int **SC, int n)
{
    int i, j, **C;
    C = (int **)calloc(n, sizeof(int *));
    *SC = (int *)calloc(n, sizeof(int));
    for (i = 0; i < n; i++)
    {
        (*SC)[i] = (SA[i] < SB[i]) ? SA[i] : SB[i];
        C[i] = (int *)calloc((*SC)[i], sizeof(int));
        for (j = 0; j < (*SC)[i]; j++)
            C[i][j] = A[i][j] + B[i][j];
    }
    return C;
}"""
assert "(*SC)[i]=(SA[i]<SB[i])?SA[i]:SB[i];" in Q1["solution"].replace(" ", "")
mk = lambda nm, M: "".join(f"    int {nm}{i}[] = {{{', '.join(map(str, rw))}}};\n" for i, rw in enumerate(M))
r = wc.c_run(d2.c_main(SUMC + "\n", mk("a", A) + mk("b", B)
                       + "    int *A[] = {a0, a1, a2}, *B[] = {b0, b1, b2}, SA[] = {2, 4, 6}, SB[] = {3, 3, 4}, *SC, i, j;\n"
                       "    int **C = sum2(A, SA, B, SB, &SC, 3);\n"
                       '    for (i = 0; i < 3; i++) { printf("%d:", SC[i]); for (j = 0; j < SC[i]; j++) printf(" %d", C[i][j]); printf(" "); }'))
assert r is None or r == "2: 33 52 3: 59 28 58 4: 96 93 80 55"

# ---------------------------------------------------------------- 22B-B-Q2 (verified)
Q2 = BANK["22B-B-Q2"]
assert "correctId" not in Q2 and "pair* indirect_friends(int** M, int size, int* new_size)" in Q2["solution"]
M = [[0, 1, 0, 0, 0, 1, 0, 0], [1, 0, 1, 0, 0, 0, 1, 0], [0, 1, 0, 0, 1, 0, 0, 1], [0, 0, 0, 0, 0, 1, 0, 1],
     [0, 0, 1, 0, 0, 1, 0, 0], [1, 0, 0, 1, 1, 0, 1, 0], [0, 1, 0, 0, 0, 1, 0, 1], [0, 0, 1, 1, 0, 0, 1, 0]]
NM = len(M)
assert all(M[i][j] == M[j][i] for i in range(NM) for j in range(NM)) and all(M[i][i] == 0 for i in range(NM))
for i, rw in enumerate(M):
    assert f"  {i}    " + "  ".join(map(str, rw)) in Q2["question"]
PAIRS = []
for i in range(NM):
    for j in range(i):
        if M[i][j] == 0:
            for k in range(NM):
                if M[i][k] == 1 and M[k][j] == 1:
                    PAIRS.append((i, j, k))
                    break
assert len(PAIRS) == 15 and (4, 1, 2) in PAIRS and M[4][1] == 0
assert M[3][0] == 0 and M[3][5] == M[0][5] == 1 and (3, 0, 5) in PAIRS
BOUND = (NM * NM - NM) // 2
assert BOUND == 28
LOOP = """for (i = 0; i < size; i++)
    for (j = 0; j < i; j++)
        if (M[i][j] == 0)
            for (k = 0; k < size; k++)
                if (M[i][k] == 1 && M[k][j] == 1)
                {
                    arr[count].i = i;
                    arr[count++].j = j;
                    break;
                }"""
TAIL = """*new_size = count;
arr = (pair *)realloc(arr, count * sizeof(pair));
return arr;"""
PAIR = "typedef struct\n{\n    int i, j;\n} pair;"
FUNC = (PAIR + "\npair *indirect_friends(int **M, int size, int *new_size)\n{\n    int i, j, k, count = 0;\n"
        "    pair *arr = (pair *)calloc((size * size - size) / 2, sizeof(pair));\n"
        + "\n".join("    " + ln for ln in (LOOP + "\n" + TAIL).split("\n")) + "\n}\n")
rows_c = "".join(f"    int m{i}[] = {{{', '.join(map(str, rw))}}};\n" for i, rw in enumerate(M))
r = wc.c_run(d2.c_main(FUNC, rows_c + "    int *M[] = {m0, m1, m2, m3, m4, m5, m6, m7}, n, t;\n"
                       "    pair *p = indirect_friends(M, 8, &n);\n    printf(\"%d\", n);\n"
                       '    for (t = 0; t < n; t++) printf(" %d-%d", p[t].i, p[t].j);'))
assert r is None or r.split() == ["15"] + [f"{i}-{j}" for i, j, _ in PAIRS]

ICS = {"i": "אַיי", "j": "גֵ'יי", "k": "קֵיי"}

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה שלב האלוף: שתי שאלות אמיתיות ממבחנים, מההתחלה ועד הסוף.", hold=0.2),
    P("בכל אחת נשתמש באותו שלד: דוגמה, אורכים, הקצאה, והחזרה דרך פרמטרים.", hold=0.4),
], stage='<div class="kicker">D08 · מערכים דינמיים ודו-ממדיים</div><h1>אלוף: שאלות אמיתיות ממבחנים</h1>'
         '<p>מטריצות משוננות, מערכי גדלים ומערך של מבנים, כמו במבחן.</p>', layout="title")

q1a = Scene("q1a", "שאלה 1: חיבור משוננים", [
    P("שאלה ראשונה. נתונים שני מערכים משוננים, אֵי ובִּי, עם אותו מספר שורות, ומערכי הגדלים שלהם.", do=show("a1", "b1")),
    P("צריך לבנות מערך שלישי, סִי. כל תא בו הוא הסכום של שני התאים המתאימים.", do=show("k-c1")),
    P("ומה האורך של כל שורה? בשורה אפס, באֵי יש שני תאים ובבִּי שלושה.", do=show("a1-hr0", "b1-hr0")),
    P("סכום אפשר לחשב רק כשיש תא בשני המערכים. לכן האורך הוא המינימום: שתיים.", do=show("k-c2")),
    P("שורה אחת: ארבע מול שלוש, אז שלוש. שורה שתיים: שש מול ארבע, אז ארבע.",
      do=hide("a1-hr0", "b1-hr0") + show("a1-hr1", "b1-hr1", "a1-hr2", "b1-hr2", "k-c3")),
    P("והתוצאה: שלושים ושלוש וחמישים ושתיים בשורה אפס, וכן הלאה.",
      do=hide("a1-hr1", "b1-hr1", "a1-hr2", "b1-hr2", "a1", "b1") + show("c1"), hold=0.3),
], stage='<div class="d2-stack"><div class="swap" style="--swap-h:640px"><div><div class="d2-stack">'
         + d2.matrix("a1", A, name="A", hidden=True, maxw=820, gap=90)
         + d2.matrix("b1", B, name="B", hidden=True, maxw=640, gap=90) + '</div></div>'
         + f'<div>{d2.matrix("c1", C, name="C", hidden=True, maxw=700, gap=90)}</div></div></div>',
   panel=f'<div class="qstem"><span class="qid">{Q1["id"]}</span>{cc("C[i][j] = A[i][j] + B[i][j]")}, '
         f'והגדלים ב-{cc("SC")} by reference.</div>'
         + st.card("k-c1", "plain", f"{cc('SA')} = 2 4 6 · {cc('SB')} = 3 3 4")
         + st.card("k-c2", "rule", f"🔑 {cc('SC[i]')} = המינימום של {cc('SA[i]')} ו-{cc('SB[i]')}")
         + st.card("k-c3", "ex", f"{cc('SC')} = 2 3 4"))

q1b = Scene("q1b", "שאלה 1: הקוד", [
    P("הקוד. מקצים את מערך המצביעים של סִי, ואת מערך הגדלים דרך הפרמטר.", do=show("s-code-h4", "s-code-h5")),
    P("מערך הגדלים מוחזר דרך הפרמטר, ולכן כותבים לתוך כוכבית אֶס סִי. רק כך הקורא יקבל אותו.",
      do=hide("s-code-h4") + show("s-t1")),
    P("בכל שורה: קודם מחשבים את המינימום, ורק אז מקצים שורה בגודל הזה.",
      do=hide("s-code-h5") + show("s-code-h8", "s-code-h9")),
    P("והלולאה הפנימית רצה עד אותו מינימום, אז אף פעם לא קוראים מחוץ לשורה הקצרה.",
      do=hide("s-code-h8", "s-code-h9") + show("s-code-h10", "s-code-h11")),
    P("המלכודת: מי שלוקח את האורך של אֵי, או את המקסימום, קורא מעבר לסוף של השורה הקצרה.", do=show("s-t2")),
    P("ומי שכותב אֶס סִי באינדקס אַיי, בלי הסוגריים והכוכבית, כותב למקום הלא נכון.", hold=0.2),
    P("ובסוף מחזירים את סִי בריטרן. שני דברים יוצאים מהפונקציה: המטריצה בריטרן, ומערך הגדלים דרך הפרמטר.",
      do=hide("s-code-h10", "s-code-h11") + show("s-code-h13")),
    P("ושימו לב: את אֵי ואת בִּי לא משחררים. השאלה לא ביקשה, והם שייכים לקורא.", hold=0.4),
], stage='<div class="d2-stack">' + wc.code("s-code", SUMC, size=22) + '</div>',
   panel=st.card("s-t1", "rule", f"🔑 {cc('*SC = calloc(...)')} · {cc('(*SC)[i] = ...')}")
         + st.card("s-t2", "trap", f"⚠️ אורך {cc('SA[i]')} או מקסימום: קריאה מחוץ לשורה"))

q2a = Scene("q2a", "שאלה 2: חברים עקיפים", [
    P("שאלה שנייה. מטריצת חברויות: מטריצה סימטרית של אפסים ואחדות. אחת אומרת ששני אנשים חברים ישירים.", do=show("g")),
    P("שני אנשים הם חברים עקיפים אם יש להם חבר משותף, והם לא חברים ישירים.", do=show("g-c1")),
    P("למשל אחד וארבע: בשורה ארבע, בעמודה אחת, יש אפס. הם לא חברים ישירים.", do=show("g-hc4_1")),
    P("אבל לשניהם יש אחת בעמודה שתיים. שתיים הוא חבר משותף, ולכן הם חברים עקיפים.",
      do=show("g-hc4_2", "g-hc1_2")),
    P("עוד דוגמה: אפס ושלוש. גם הם לא חברים ישירים, ולשניהם יש אחת בעמודה חמש. אז גם הם זוג עקיף.",
      do=hide("g-hc4_1", "g-hc4_2", "g-hc1_2") + show("g-hc3_0", "g-hc3_5", "g-hc0_5")),
    P("ושימו לב: מספיק חבר משותף אחד. גם אם יש כמה, הזוג נספר פעם אחת בלבד.",
      do=hide("g-hc3_0", "g-hc3_5", "g-hc0_5")),
    P("צריך להחזיר מערך של כל הזוגות האלה, כל זוג פעם אחת. וכל זוג הוא מבנה עם שני אינדקסים.",
      do=show("g-code")),
    P("כמה זוגות יהיו? לא יודעים מראש. אז מקצים לפי החסם: כל הזוגות האפשריים, אֶן בריבוע פחות אֶן, חלקי שתיים.",
      do=show("g-c2")),
    P("עבור שמונה אנשים: עשרים ושמונה. ובסוף נקטין עם ריאלוק.", hold=0.3),
], stage='<div class="d2-row">' + d2.grid("g", M, cw=52, h=50, hidden=True, maxw=540)
         + '<div id="g-code" class="h">' + wc.code("g-pc", PAIR, size=26) + '</div></div>',
   panel=f'<div class="qstem"><span class="qid">{Q2["id"]}</span>מערך של כל זוגות החברים העקיפים, '
         'וגודלו by reference.</div>'
         + st.card("g-c1", "rule", f"🔑 עקיפים: {cc('M[i][j] == 0')} ויש {cc('k')} משותף")
         + st.card("g-c2", "ex", "חסם: $\\frac{n^2-n}{2}$ = 28 זוגות"))

q2b = Scene("q2b", "שאלה 2: הקוד", [
    P("הלולאות. גֵ'יי רץ רק עד אַיי, כלומר רק מתחת לאלכסון. כך כל זוג נבדק פעם אחת, ולא גם הפוך.",
      do=show("l-code-h1", "l-code-h2")),
    P("אם יש אחת בתא, הם חברים ישירים, ומדלגים עליהם. רק אפס ממשיך לבדיקה.",
      do=hide("l-code-h1", "l-code-h2") + show("l-code-h3")),
    P("אחר כך מחפשים חבר משותף קֵיי. ברגע שנמצא אחד, רושמים את הזוג ויוצאים עם ברייק.",
      do=hide("l-code-h3") + show("l-code-h5", "l-code-h9")),
    P("בלי הברייק, זוג עם שני חברים משותפים היה נרשם פעמיים.", do=show("l-t1")),
    P("בדוגמה יוצאים חמישה עשר זוגות. אז שומרים את המונה בפרמטר, ומקטינים את המערך בדיוק לגודל הזה.",
      do=hide("l-code-h5", "l-code-h9") + show("t-code", "t-code-h1", "t-code-h2", "l-c1")),
    P("ואם אין אף זוג? השאלה דורשת להחזיר נָאל ואפס. ריאלוק לאפס בתים תלוי במימוש, אז במקרה הזה עדיף לשחרר ולהחזיר נָאל במפורש.",
      do=hide("t-code-h1", "t-code-h2") + show("l-t2"), hold=0.4),
], stage='<div class="d2-stack">' + wc.code("l-code", LOOP, size=22)
         + wc.code("t-code", TAIL, size=22).replace('class="code ', 'class="code h ', 1) + '</div>',
   panel=st.card("l-t1", "trap", f"⚠️ בלי {cc('break')}: אותו זוג נרשם כמה פעמים")
         + st.card("l-c1", "ex", f"בדוגמה: {cc('*new_size')} = 15")
         + st.card("l-t2", "trap", f"⚠️ אין זוגות: {cc('free')} ו-{cc('NULL')}, לא {cc('realloc')} לאפס"))

recap = Scene("recap", "סיכום", [
    P("לסיכום, השלד שחוזר בכל שאלה: קודם מציירים דוגמה, ורושמים את האורך של כל שורה.", do=show("r-1")),
    P("מקצים את מערך המצביעים, ואז כל שורה בגודל המדויק שלה.", do=show("r-2")),
    P("מה שמוחזר דרך פרמטר נכתב דרך כוכבית, עם סוגריים לפני האינדקס.", do=show("r-3")),
    P("וכשהגודל לא ידוע מראש: מקצים לפי חסם, ומקטינים עם ריאלוק. בהצלחה במבחן!", do=show("r-4"), hold=0.6),
], stage='<div class="d2-stack">' + d2.matrix("r-m", C, name="C", maxw=700, gap=90) + '</div>',
   panel=st.card("r-1", "rule", "🔑 דוגמה + אורך כל שורה")
         + st.card("r-2", "rule", "🔑 מערך מצביעים, ואז שורה בגודל מדויק")
         + st.card("r-3", "rule", f"🔑 {cc('*out = ...')} · {cc('(*out)[i]')}")
         + st.card("r-4", "rule", f"🔑 חסם → מילוי → {cc('realloc')}"))

VIDEO = Video("D08", "dyn_2d", "אלוף: שאלות אמיתיות ממבחנים", [title, q1a, q1b, q2a, q2b, recap],
              bank={"19S-A-Q3": None, "22B-B-Q2": None})
