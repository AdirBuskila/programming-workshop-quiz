# -*- coding: utf-8 -*-
"""D02 · הקצאת מטריצה rows × cols — video script (build: tools/video/vid.py D02).

Source: courses/dyn_2d/C02.js (lesson + goal). Exam anchor: original בסגנון מבחן (bank={}): a function
identity(n) that returns an n x n dynamic matrix with 1 on the main diagonal and 0 elsewhere; solved for n = 3, with
its trap (malloc leaves garbage where the zeros must be). 22B-B-Q2 is kept for the boss video D08.
Avoided on purpose: every C02 quiz case (the main() order with alloc_matrix(2, 3) and m[1][2] = 7; calloc for the
pointer array of a 3x4 matrix; the 72 bytes of a 3x4 matrix; the calloc(rows, ...) row bug in a 2x3 matrix) and the
C01 cases. The lesson's own function is taught with a new name (new_matrix) on a new 2x5 matrix: 56 bytes.
Every value is computed here and checked by compiling the C with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_code as wc
import w_dyn_2d as d2
from w_code import cc

# ---------------------------------------------------------------- data (verified)
PTR, INTS = 8, 4                                   # 64-bit: sizeof(int *), sizeof(int)
R, C = 2, 5
BYTES_PTR, BYTES_ROWS = R * PTR, R * C * INTS
assert (BYTES_PTR, BYTES_ROWS, BYTES_PTR + BYTES_ROWS) == (16, 40, 56)
NEWM = """int **new_matrix(int rows, int cols)
{
    int i;
    int **m = (int **)calloc(rows, sizeof(int *));
    for (i = 0; i < rows; i++)
        m[i] = (int *)calloc(cols, sizeof(int));
    return m;
}"""
COUNT = ("static long total = 0;\n#define calloc(n, s) (total += (long)(n) * (long)(s), calloc(n, s))\n")
r = wc.c_run(d2.c_main(COUNT + NEWM + "\n", f'    int **m = new_matrix({R}, {C}), i, j, z = 0;\n'
                       f'    for (i = 0; i < {R}; i++) for (j = 0; j < {C}; j++) z += m[i][j] == 0;\n'
                       '    printf("%ld %d %d %d", total, (int)sizeof(int *), (int)sizeof(int), z);'))
assert r is None or r == f"56 8 4 {R * C}"

IDENT = """int **identity(int n)
{
    int i;
    int **e = (int **)calloc(n, sizeof(int *));
    for (i = 0; i < n; i++)
    {
        e[i] = (int *)calloc(n, sizeof(int));
        e[i][i] = 1;
    }
    return e;
}"""
N = 3
I3 = [[1 if i == j else 0 for j in range(N)] for i in range(N)]
r = wc.c_run(d2.c_main(IDENT + "\n", f'    int **e = identity({N}), i, j;\n'
                       f'    for (i = 0; i < {N}; i++) for (j = 0; j < {N}; j++) printf("%d ", e[i][j]);'))
assert r is None or r.split() == [str(v) for row in I3 for v in row]
IB = N * PTR + N * N * INTS
assert IB == 60

ROWS, COLS, MM, II = "רוֹאוּז", "קוֹלְז", "אֶם", "אַיי"
SAYC = {"rows": ROWS, "cols": COLS, "new_matrix": "נְיוּ מֵטְרִיקְס", "identity": "אַיידֶנְטִיטִי", "e": "אִי"}
assert wc.say_code("calloc(rows, sizeof(int *))", SAYC) == "קָאלוֹק רוֹאוּז סַייז אוֹף אִינְט כוכבית"

Z = [[0] * C for _ in range(R)]
GARB = [["?"] * N for _ in range(N)]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכתוב פונקציה שמקצה מטריצה דינמית מאופסת, בכל גודל.", hold=0.2),
    P("נחשב בדיוק כמה בתים היא תופסת, ונפתור שאלה בסגנון מבחן: מטריצת יחידה.", hold=0.4),
], stage='<div class="kicker">D02 · מערכים דינמיים ודו-ממדיים</div><h1>הקצאת מטריצה rows × cols</h1>'
         '<p>פונקציה שמקצה מטריצה דינמית מאופסת, וכמה בתים היא תופסת.</p>', layout="title")

func = Scene("func", "הפונקציה", [
    P("הפונקציה מקבלת מספר שורות ומספר עמודות, ומחזירה מטריצה. לכן הטיפוס שהיא מחזירה הוא מצביע למצביע.",
      do=show("f-code", "f-code-h1")),
    P("שלב ראשון: מערך המצביעים. איבר אחד לכל שורה.", do=hide("f-code-h1") + show("f-code-h4", "fm-outer")),
    P(f"שימו לב לגודל האיבר: {cc('sizeof(int *)')}. כל איבר כאן הוא מצביע, לא מספר.",
      say=f"שימו לב לגודל האיבר: {wc.say_code('sizeof(int *)')}. כל איבר כאן הוא מצביע, לא מספר.", do=show("f-c1")),
    P("שלב שני: לולאה על השורות. כל שורה מקבלת הקצאה משלה.",
      do=hide("f-code-h4") + show("f-code-h5", "f-code-h6", "fm-row0")),
    P(f"והפעם הגודל הוא מספר העמודות, כפול {cc('sizeof(int)')}, כי בשורה יושבים מספרים.",
      say=f"והפעם הגודל הוא מספר העמודות, כפול {wc.say_code('sizeof(int)')}, כי בשורה יושבים מספרים.",
      do=show("fm-row1", "f-c2")),
    P("ובסוף מחזירים את הכתובת של מערך המצביעים. היא כל מה שהקורא צריך.",
      do=hide("f-code-h5", "f-code-h6") + show("f-code-h7", "fm-hv"), hold=0.3),
], stage='<div class="d2-stack">' + wc.code("f-code", NEWM, size=26)
         + d2.matrix("fm", Z, name="m", build=True) + '</div>',
   panel=st.card("f-c1", "ex", f"מערך המצביעים: {cc('rows')} איברים של {cc('sizeof(int *)')}")
         + st.card("f-c2", "ex", f"כל שורה: {cc('cols')} איברים של {cc('sizeof(int)')}"))

zero = Scene("calloc", "למה calloc", [
    P(f"למה {cc('calloc')} ולא {cc('malloc')}? שתיהן מקצות זיכרון, אבל רק אחת מנקה אותו.",
      say="למה קָאלוֹק ולא מָאלוֹק? שתיהן מקצות זיכרון, אבל רק אחת מנקה אותו.", do=show("z1")),
    P(f"{cc('calloc')} מקבלת מספר איברים וגודל של איבר, ומאפסת כל בית. לכן כל התאים מתחילים באפס.",
      say="קָאלוֹק מקבלת מספר איברים וגודל של איבר, ומאפסת כל בית. לכן כל התאים מתחילים באפס.",
      do=show("z-c1")),
    P(f"{cc('malloc')} מקבלת רק מספר בתים, ולא נוגעת בתוכן. מה שהיה שם קודם נשאר: זבל.",
      say="מָאלוֹק מקבלת רק מספר בתים, ולא נוגעת בתוכן. מה שהיה שם קודם נשאר: זבל.",
      do=hide("z1") + show("z2", "z-c2")),
    P("אז כשהשאלה אומרת שהמטריצה מתחילה באפסים, בוחרים בקאלוק, ולא צריך לולאת איפוס.",
      do=show("z-r"), hold=0.4),
], stage='<div class="d2-stack"><div class="swap" style="--swap-h:430px">'
         f'<div>{d2.matrix("z1", Z, name="m", hidden=True)}</div>'
         f'<div>{d2.matrix("z2", [["?"] * C for _ in range(R)], name="m", hidden=True)}</div></div></div>',
   panel=st.card("z-c1", "ex", f"{cc('calloc(n, size)')}: {cc('n')} איברים, מאופסים")
         + st.card("z-c2", "trap", f"⚠️ {cc('malloc(bytes)')}: התוכן לא מאופס (זבל)")
         + st.card("z-r", "rule", f"🔑 מטריצה שמתחילה באפסים: {cc('calloc')}"))

LOCAL = """int **bad(void)
{
    int a[2][5];
    return a;        /* a dies here */
}"""
life = Scene("life", "למה דינמית", [
    P("רגע לפני שממשיכים: למה בכלל להקצות? למה לא להגדיר מערך דו-ממדי רגיל בתוך הפונקציה ולהחזיר אותו?",
      do=show("lf-code")),
    P("כי מערך מקומי חי רק כל עוד הפונקציה רצה. ברגע שהיא חוזרת, הזיכרון שלו משתחרר מעצמו.",
      do=show("lf-code-h4", "lf-t")),
    P("מי שמחזיר את הכתובת שלו, מחזיר כתובת של זיכרון שכבר לא שייך לאף אחד. וגם הטיפוס לא מתאים למצביע למצביע.",
      hold=0.2),
    P("זיכרון שהוקצה דינמית, לעומת זאת, נשאר בחיים עד שמישהו קורא לפְרִי. לכן אפשר להחזיר אותו בבטחה.",
      do=hide("lf-code-h4") + show("lf-r")),
    P("ויש יתרון נוסף: הגודל נקבע בזמן ריצה, לפי הפרמטרים, ולא צריך לדעת אותו כשכותבים את הקוד.", do=show("lf-c"), hold=0.4),
], stage='<div class="d2-stack">' + wc.code("lf-code", LOCAL, size=34) + '</div>',
   panel=st.card("lf-t", "trap", "⚠️ מערך מקומי מת כשהפונקציה חוזרת")
         + st.card("lf-r", "rule", f"🔑 זיכרון דינמי חי עד {cc('free')}")
         + st.card("lf-c", "ex", "הגודל נקבע בזמן ריצה"))

nbytes = Scene("bytes", "כמה בתים", [
    P("כמה בתים תופסת מטריצה של שתי שורות וחמש עמודות? סופרים כל הקצאה לחוד.", do=show("b-m")),
    P("על מחשב של שישים וארבע סיביות, מצביע תופס שמונה בתים, ומספר שלם תופס ארבעה.", do=show("b-c0")),
    P("מערך המצביעים: שני איברים, שמונה בתים כל אחד. שישה עשר בתים.", do=show("b-m-hp0", "b-m-hp1", "b-c1")),
    P("כל שורה: חמישה מספרים, ארבעה בתים כל אחד, כלומר עשרים. ושתי שורות: ארבעים בתים.",
      do=hide("b-m-hp0", "b-m-hp1") + show("b-m-hr0", "b-m-hr1", "b-c2")),
    P("סך הכל: שישה עשר ועוד ארבעים, חמישים ושישה בתים.", do=show("b-c3"), hold=0.3),
    P("הטעות הנפוצה: לשכוח את מערך המצביעים, ולספור רק את התאים. כאן זה היה נותן ארבעים במקום חמישים ושש.",
      do=hide("b-m-hr0", "b-m-hr1") + show("b-t"), hold=0.4),
], stage='<div class="d2-stack">' + d2.matrix("b-m", Z, name="m", vtype="int **")
         + '<div class="d2-calc h" id="b-c3">2·8 + 2·5·4 = 16 + 40 = <b>56</b></div></div>',
   panel=st.card("b-c0", "plain", f"{cc('sizeof(int *)')} = 8 · {cc('sizeof(int)')} = 4")
         + st.card("b-c1", "ex", "מערך המצביעים: 2 · 8 = 16 בתים")
         + st.card("b-c2", "ex", "שורות: 2 · 5 · 4 = 40 בתים")
         + st.card("b-t", "trap", "⚠️ לא לשכוח את מערך המצביעים בספירה"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: כתבו פונקציה שמקבלת מספר אֶן, ומחזירה מטריצת יחידה דינמית בגודל אֶן על אֶן.",
      do=show("e-q")),
    P("במטריצת יחידה יש אחת על האלכסון הראשי, ואפס בכל שאר התאים."),
    P("השלד הוא בדיוק הפונקציה שכתבנו: מערך מצביעים, ושורה לכל מצביע.", do=show("e-code", "e-code-h4")),
    P("וכאן ההחלטה החשובה: קאלוק מאפס את כל השורה, ולכן אין צורך לכתוב אפסים בלולאה.",
      do=hide("e-code-h4") + show("e-code-h7", "em-row0", "em-row1", "em-row2", "em-outer")),
    P(f"נשאר רק לכתוב אחת בתא האלכסון של כל שורה: {cc('e[i][i] = 1')}.",
      say="נשאר רק לכתוב אחת בתא האלכסון של כל שורה: אִי באינדקסים אַיי ואַיי שווה אחת.",
      do=hide("e-code-h7") + show("e-code-h8")),
    P("בשורה אפס, התא אפס. בשורה אחת, התא אחת. ובשורה שתיים, התא שתיים.",
      do=hide("em-v0_0", "em-v1_1", "em-v2_2") + show("em-w0_0", "em-w1_1", "em-w2_2", "em-hc0_0", "em-hc1_1", "em-hc2_2")),
    P("עבור אֶן שווה שלוש, היא תופסת עשרים וארבעה בתים למצביעים, ועוד שלושים ושישה לתאים: שישים.",
      do=hide("e-code-h8", "em-hc0_0", "em-hc1_1", "em-hc2_2") + show("e-c1"), hold=0.3),
    P("והמלכודת: מי שכותב מאלוק בשורות, מקבל אחת על האלכסון, וזבל בכל שאר התאים.",
      do=hide("e-m1") + show("e-m2", "e-t")),
    P("התוצאה כבר לא מטריצת יחידה. עם מאלוק חייבים לאפס בעצמכם, ועם קאלוק זה מגיע מוכן.", hold=0.4),
], stage='<div class="d2-row">' + wc.code("e-code", IDENT, size=20)
         + '<div class="swap" style="--swap-h:340px;width:400px">'
         + f'<div id="e-m1">{d2.matrix("em", [[0] * N for _ in range(N)], name="e", build=True, alt={(i, i): 1 for i in range(N)}, maxw=390)}</div>'
         + f'<div id="e-m2" class="h">{d2.matrix("eg", [[1 if i == j else "?" for j in range(N)] for i in range(N)], name="e", maxw=390)}</div>'
         + '</div></div>',
   panel='<div class="qstem"><span class="qid">בסגנון מבחן</span>כתבו פונקציה שמחזירה מטריצת יחידה דינמית '
         f'בגודל {cc("n × n")}: 1 על האלכסון, 0 בשאר.</div>'
         + st.card("e-q", "plain", f"{cc('int **identity(int n)')}")
         + st.card("e-c1", "ex", "n = 3: 3·8 + 9·4 = 60 בתים")
         + st.card("e-t", "trap", f"⚠️ {cc('malloc')} בשורות: זבל מחוץ לאלכסון"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מקצים מטריצה בשני שלבים. קודם מערך המצביעים, ואז כל שורה בלולאה.", do=show("r-1")),
    P(f"למערך המצביעים הגודל הוא {cc('sizeof(int *)')}, ולשורות {cc('sizeof(int)')}.",
      say=f"למערך המצביעים הגודל הוא {wc.say_code('sizeof(int *)')}, ולשורות {wc.say_code('sizeof(int)')}.",
      do=show("r-2")),
    P("סך הבתים: שורות כפול שמונה, ועוד שורות כפול עמודות כפול ארבע.", do=show("r-3")),
    P("וכשהמטריצה צריכה להתחיל באפסים, משתמשים בקאלוק. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="d2-stack">' + wc.code("r-code", NEWM, size=28) + '</div>',
   panel=st.card("r-1", "rule", "🔑 מערך מצביעים, ואז שורה לכל מצביע")
         + st.card("r-2", "rule", f"🔑 {cc('sizeof(int *)')} למצביעים · {cc('sizeof(int)')} לתאים")
         + st.card("r-3", "rule", "🔑 בתים = rows·8 + rows·cols·4")
         + st.card("r-4", "trap", f"⚠️ אפסים? {cc('calloc')}, לא {cc('malloc')}"))

VIDEO = Video("D02", "dyn_2d", "הקצאת מטריצה rows × cols", [title, func, life, zero, nbytes, exam, recap], bank={})
