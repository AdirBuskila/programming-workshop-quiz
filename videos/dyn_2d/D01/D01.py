# -*- coding: utf-8 -*-
"""D01 · מערך של מצביעים: int ** — video script (build: tools/video/vid.py D01).

Source: courses/dyn_2d/C01.js (lesson + goal). Exam anchor: 22B-A-Q4b (`double (**q) ();`: what does q point to,
key c = a pointer to a function), an MCQ that no guided quiz uses. It fits the level as the same reading of two
stars: q -> a pointer -> the thing that pointer points to. Solved in full, with its trap (the parentheses).
Avoided on purpose: every C01 quiz case (the type of m[1] asked as a question; the 2x3 matrix m[i][j] = i*10+j with
m[1][2] and *(*m + 1); the 4x5 allocation count; sizeof(int *) asked as a question; the m[j][i] transposed print of
0..8), the C02 byte counts (3x4 -> 72) and every boss item. The lesson's rules (one index gives a row, two give a
number, r rows = r + 1 allocations) are taught as rules, on a new 3x4 matrix named g with new values; the access
example is g[2][1] through *(*(g + 2) + 1).
Every value is computed here and checked by compiling the C with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_dyn_2d as d2
from w_code import cc

# ---------------------------------------------------------------- data (verified)
G = [[5, 8, 1, 4], [7, 0, 9, 2], [3, 6, 2, 8]]
R, C = len(G), len(G[0])
assert (R, C) == (3, 4) and G[2][1] == 6
ALLOCS = R + 1
assert ALLOCS == 4
fill = "".join(f"    g[{i}][{j}] = {G[i][j]};\n" for i in range(R) for j in range(C))
SRC = d2.c_main("", f"""    int i, **g = (int **)calloc({R}, sizeof(int *));
    for (i = 0; i < {R}; i++)
        g[i] = (int *)calloc({C}, sizeof(int));
{fill}    printf("%d %d ", g[2][1], *(*(g + 2) + 1));
    printf("%s %s %s", _Generic(g, int **: "pp", default: "x"), _Generic(g[2], int *: "p", default: "x"),
           _Generic(g[2][1], int: "i", default: "x"));""")
r = wc.c_run(SRC)
assert r is None or r == "6 6 pp p i"
ADDR = d2.ADDRS[:R]
assert len(set(ADDR)) == R

# exam 22B-A-Q4b
Q = BANK["22B-A-Q4b"]
assert "double (**q) ();" in Q["question"] and Q["correctId"] == "c"
OPTS = {o["id"]: o["value"] for o in Q["options"]}
assert OPTS["c"] == "על פוינטר לפונקציה" and OPTS["a"] == "על פוינטר ל-`double`"
QSRC = d2.c_main("double half(void) { return 0.5; }\n",
                 '    double (*fp)() = half;\n    double (**q)() = &fp;\n    printf("%.1f %d", (*q)(), *q == half);')
r = wc.c_run(QSRC)
assert r is None or r == "0.5 1"                       # q -> fp -> the function half


def md(s):
    """bank option text: `code` -> <code>"""
    parts = s.split("`")
    return "".join(cc(p) if k % 2 else p for k, p in enumerate(parts))


# ---------------------------------------------------------------- stage pieces
ALLOC = """int **g = (int **)calloc(3, sizeof(int *));
for (i = 0; i < 3; i++)
    g[i] = (int *)calloc(4, sizeof(int));"""
GSAY, INT = "גִ'י", "אִינְט"
PP2 = f"{INT} כוכבית כוכבית"
P1 = f"{INT} כוכבית"
QQ = "קְיוּ"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נראה איך נראית מטריצה דינמית בזיכרון: לא בלוק אחד, אלא מערך של מצביעים.", hold=0.2),
    P("נבין מה הטיפוס של כל ביטוי, ונפתור שאלה אמיתית ממבחן על מצביע למצביע.", hold=0.4),
], stage='<div class="kicker">D01 · מערכים דינמיים ודו-ממדיים</div><h1>מערך של מצביעים: int **</h1>'
         '<p>מה מטריצה דינמית היא בזיכרון, מה הטיפוס של כל ביטוי, וכמה הקצאות היא דורשת.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("מטריצה רגילה, סטטית, יושבת בזיכרון בבלוק אחד רציף: שורה אחרי שורה.", do=show("i-c1")),
    P("מטריצה דינמית בנויה אחרת. נבנה כאן אחת עם שלוש שורות וארבע עמודות.", do=show("b1")),
    P(f"קודם מקצים מערך של שלושה מצביעים. את הכתובת שלו שומרים במשתנה {cc('g')}.",
      say=f"קודם מקצים מערך של שלושה מצביעים. את הכתובת שלו שומרים במשתנה {GSAY}.",
      do=show("b1-outer", "a-code-h1")),
    P("עכשיו, בלולאה, מקצים כל שורה לחוד: ארבעה מספרים שלמים בכל פעם.",
      do=hide("a-code-h1") + show("a-code-h2", "a-code-h3", "b1-row0")),
    P("הכתובת של השורה נכתבת לתוך התא המתאים במערך המצביעים.", do=show("b1-row1")),
    P("וכך גם השורה האחרונה.", do=show("b1-row2"), hold=0.2),
    P("שימו לב לכתובות: כל שורה יושבת במקום אחר בזיכרון, בלי שום קשר לשכנות שלה.",
      do=hide("a-code-h2", "a-code-h3") + show("b1-ad", "i-c2")),
    P("רק מערך המצביעים עצמו רציף. ממנו יוצאים חצים, והם מחברים את השורות למטריצה אחת.",
      do=show("b1-hp0", "b1-hp1", "b1-hp2"), hold=0.3),
], stage='<div class="d2-stack">' + wc.code("a-code", ALLOC, size=26)
         + d2.matrix("b1", G, name="g", build=True, addrs=ADDR) + '</div>',
   panel=st.card("i-c1", "plain", "סטטית: בלוק אחד רציף, שורה אחרי שורה")
         + st.card("i-c2", "ex", "דינמית: <b>מערך מצביעים</b> רציף, ו<b>כל שורה</b> בהקצאה משלה"))

types = Scene("types", "שלושה טיפוסים", [
    P("עכשיו נשאל על כל ביטוי: מה הטיפוס שלו? יש כאן שלוש רמות.", do=show("b2")),
    P(f"{cc('g')} עצמו מחזיק כתובת של מערך מצביעים. לכן הטיפוס שלו הוא {cc('int **')}.",
      say=f"{GSAY} עצמו מחזיק כתובת של מערך מצביעים. לכן הטיפוס שלו הוא {PP2}.", do=show("b2-hv", "t-c1")),
    P("שתי כוכביות: מצביע, למשהו שגם הוא מצביע."),
    P(f"אינדקס אחד, {cc('g[2]')}, הוא תא אחד במערך המצביעים: הכתובת של שורה שתיים.",
      say=f"אינדקס אחד, {GSAY} באינדקס שתיים, הוא תא אחד במערך המצביעים: הכתובת של שורה שתיים.",
      do=hide("b2-hv") + show("b2-hp2", "b2-hr2")),
    P(f"לכן הטיפוס שלו הוא {cc('int *')}: מצביע לשורה שלמה, ולא מספר.",
      say=f"לכן הטיפוס שלו הוא {P1}: מצביע לשורה שלמה, ולא מספר.", do=show("t-c2")),
    P(f"ושני אינדקסים, {cc('g[2][1]')}, נכנסים לתוך השורה: זה כבר המספר עצמו, שש.",
      say=f"ושני אינדקסים, {GSAY} באינדקסים שתיים ואחת, נכנסים לתוך השורה: זה כבר המספר עצמו, שש.",
      do=hide("b2-hp2", "b2-hr2") + show("b2-hc2_1", "t-c3")),
    P(f"הטיפוס שלו הוא {cc('int')}. כל אינדקס מוריד כוכבית אחת.",
      say=f"הטיפוס שלו הוא {INT}. כל אינדקס מוריד כוכבית אחת.", do=show("t-r"), hold=0.4),
], stage='<div class="d2-stack">' + d2.matrix("b2", G, name="g", vtype="int **", hidden=True) + '</div>',
   panel=st.card("t-c1", "ex", f"{cc('g')} → {cc('int **')}")
         + st.card("t-c2", "ex", f"{cc('g[2]')} → {cc('int *')} (שורה)")
         + st.card("t-c3", "ex", f"{cc('g[2][1]')} → {cc('int')} (המספר 6)")
         + st.card("t-r", "rule", "🔑 אינדקס אחד נותן שורה. שני אינדקסים נותנים איבר"))

DEREF = "*(*(g + 2) + 1)"
access = Scene("access", "מה עושים שני האינדקסים", [
    P("מה המחשב עושה בפועל כשכותבים שני אינדקסים? נפרק את זה לצעדים.", do=show("x-1")),
    P(f"{cc('g[2][1]')} שקול לביטוי הזה, עם כוכביות וחיבור.",
      say=f"{GSAY} באינדקסים שתיים ואחת שקול לביטוי הזה, עם כוכביות וחיבור.", do=show("x-2")),
    P(f"צעד ראשון: {cc('g + 2')}. מתקדמים שני תאים במערך המצביעים.",
      say=f"צעד ראשון: {GSAY} ועוד שתיים. מתקדמים שני תאים במערך המצביעים.", do=show("b3-hp2")),
    P("צעד שני: הכוכבית הפנימית קוראת את התא הזה, ומקבלים את הכתובת של שורה שתיים.",
      do=show("b3-hr2")),
    P("צעד שלישי: ועוד אחת. בתוך השורה מתקדמים תא אחד, כי כל תא הוא מספר שלם.",
      do=hide("b3-hp2") + show("b3-hc2_1")),
    P("וצעד אחרון: הכוכבית החיצונית קוראת את המספר. שוב שש, בדיוק כמו עם האינדקסים.", do=show("x-3"), hold=0.3),
    P("ומה אם נכתוב אינדקס עמודה ארבע? בשורה יש רק ארבעה תאים, מאפס עד שלוש.", do=hide("b3-hc2_1") + show("x-t")),
    P("המחשב לא יעצור אתכם. הוא פשוט יקרא זיכרון שלא שייך לשורה. האחריות על הגבולות היא שלכם.", hold=0.4),
], stage='<div class="d2-stack">' + d2.matrix("b3", G, name="g") + '</div>',
   panel=st.card("x-1", "plain", f"{cc('g[2][1]')}")
         + st.card("x-2", "ex", f"{cc('g[2][1]')} ≡ {cc(DEREF)}")
         + st.card("x-3", "rule", "🔑 תא במערך מצביעים → שורה; תא בשורה → מספר")
         + st.card("x-t", "trap", f"⚠️ {cc('g[2][4]')}: מחוץ לשורה. אין בדיקת גבולות"))

count = Scene("count", "כמה הקצאות", [
    P("שאלה שחוזרת במבחנים: כמה פעמים קראנו להקצאה כדי לבנות את המטריצה הזאת?", do=show("c-code")),
    P("קריאה אחת למערך המצביעים.", do=show("c-code-h1", "b4-hv", "k-1")),
    P("ועוד קריאה אחת לכל שורה: שלוש שורות, שלוש קריאות.",
      do=hide("c-code-h1", "b4-hv") + show("c-code-h3", "b4-hr0", "b4-hr1", "b4-hr2", "k-2")),
    P("סך הכל ארבע הקצאות, וארבעה בלוקים נפרדים בזיכרון.", do=show("k-3"), hold=0.3),
    P("ובאופן כללי: מטריצה עם אֶר שורות דורשת אֶר ועוד אחת הקצאות. מספר העמודות לא משנה כאן.",
      do=hide("c-code-h3", "b4-hr0", "b4-hr1", "b4-hr2") + show("k-r"), hold=0.4),
], stage='<div class="d2-stack">' + wc.code("c-code", ALLOC, size=26) + d2.matrix("b4", G, name="g") + '</div>',
   panel=st.card("k-1", "ex", "מערך המצביעים: הקצאה 1")
         + st.card("k-2", "ex", "שורות: 3 הקצאות")
         + st.card("k-3", "plain", "<b>סך הכל: 4 בלוקים</b>")
         + st.card("k-r", "rule", "🔑 $r$ שורות → $r+1$ הקצאות"))

opts = [(k, md(OPTS[k])) for k in "abcdef"]
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן, באותו רעיון של שתי כוכביות. נתונה ההצהרה הזאת.", do=show("e-code")),
    P(f"על מה מצביע {cc('q')}? יש שש תשובות לבחירה.", say=f"על מה מצביע {QQ}? יש שש תשובות לבחירה.",
      do=show("e-opts")),
    P("קוראים הצהרה מהשם החוצה. מתחילים מבפנים, מהסוגריים.", do=show("e-code-h1")),
    P(f"בתוך הסוגריים: {cc('**q')}. כמו אצל {cc('g')}, שתי כוכביות: {cc('q')} מצביע למצביע.",
      say=f"בתוך הסוגריים: כוכבית כוכבית {QQ}. כמו אצל {GSAY}, שתי כוכביות: {QQ} מצביע למצביע.", do=show("e-s1")),
    P("אחרי הסוגריים באים סוגריים ריקים של קריאה. כלומר המצביע השני מצביע על פונקציה.", do=show("e-s2")),
    P(f"והמילה {cc('double')} בהתחלה היא מה שהפונקציה מחזירה.",
      say="והמילה דַאבְּל בהתחלה היא מה שהפונקציה מחזירה.", do=show("e-s3")),
    P(f"אז {cc('q')} הוא מצביע למצביע לפונקציה. השאלה שואלת על מה הוא מצביע: על מצביע לפונקציה.",
      say=f"אז {QQ} הוא מצביע למצביע לפונקציה. השאלה שואלת על מה הוא מצביע: על מצביע לפונקציה.",
      do=show("e-ok-c"), hold=0.3),
    P("ועכשיו המלכודות. מי שמדלג על הסוגריים הריקים עונה מצביע לדאבל, או מצביע למצביע לדאבל.",
      do=show("e-x-a", "e-x-d")),
    P("זה היה נכון רק בלי הסוגריים של הקריאה, אבל הם שם.", do=show("e-t")),
    P("ומי שסופר רק כוכבית אחת עונה על פונקציה. אבל יש שתיים, אז בדרך יש עוד מצביע.", do=show("e-x-b")),
    P(f"ו-{cc('q')} הוא לא פונקציה: הסוגריים סביב הכוכביות קובעים שהוא מצביע. מכאן גם שאר התשובות נופלות.",
      say=f"ו{QQ} הוא לא פונקציה: הסוגריים סביב הכוכביות קובעים שהוא מצביע. מכאן גם שאר התשובות נופלות.",
      do=show("e-x-e", "e-x-f"), hold=0.4),
], stage='<div class="d2-stack">' + wc.code("e-code", "double (**q) ();", size=46)
         + st.card("e-s1", "ex", f"{cc('(**q)')}: מצביע למצביע")
         + st.card("e-s2", "ex", f"{cc('()')}: ... לפונקציה")
         + st.card("e-s3", "ex", f"{cc('double')}: שמחזירה {cc('double')}")
         + st.card("e-t", "trap", "⚠️ לא לדלג על הסוגריים הריקים: הם הופכים את היעד לפונקציה") + '</div>',
   panel=f'<div class="qstem"><span class="qid">{Q["id"]}</span>על מה מצביע {cc("q")}?</div>' + st.options("e", opts))

recap = Scene("recap", "סיכום", [
    P(f"לסיכום: מטריצה דינמית היא מערך של מצביעים, וכל מצביע מראה על שורה שהוקצתה לחוד.", do=show("r-1")),
    P(f"המשתנה הוא {cc('int **')}. אינדקס אחד נותן שורה מסוג {cc('int *')}, ושני אינדקסים נותנים מספר.",
      say=f"המשתנה הוא {PP2}. אינדקס אחד נותן שורה מסוג {P1}, ושני אינדקסים נותנים מספר.", do=show("r-2")),
    P("מטריצה עם אֶר שורות דורשת אֶר ועוד אחת הקצאות.", do=show("r-3")),
    P("ובהצהרה מסובכת קוראים מהשם החוצה, ולא מדלגים על אף סוגריים. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="d2-stack">' + d2.matrix("b5", G, name="g", vtype="int **") + '</div>',
   panel=st.card("r-1", "rule", "🔑 מערך מצביעים + שורה נפרדת לכל מצביע")
         + st.card("r-2", "rule", f"🔑 {cc('g')}: {cc('int **')} · {cc('g[i]')}: {cc('int *')} · {cc('g[i][j]')}: {cc('int')}")
         + st.card("r-3", "rule", "🔑 $r$ שורות → $r+1$ הקצאות")
         + st.card("r-4", "trap", "⚠️ הצהרה: מהשם החוצה, כולל הסוגריים"))

VIDEO = Video("D01", "dyn_2d", "מערך של מצביעים: int **", [title, idea, types, access, count, exam, recap],
              bank={"22B-A-Q4b": "c"})
