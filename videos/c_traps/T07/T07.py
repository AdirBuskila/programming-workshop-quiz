# -*- coding: utf-8 -*-
"""T07 · אתחול והקצאה — video script (build: tools/video/vid.py T07).

Source: courses/c_traps/C07.js (lesson + goal). Exam anchor: 21B-A-Q4a ("what is initialized by default?" key: the
constants of an enum type), an MCQ no guided quiz uses. The options are shown shortened (same ids, same meaning) and
never named by position. Its sister question 20B-B-Q4a is not used.
Avoided on purpose: every C07 quiz case — int g; static int s; int a[5] = {1, 2} printed; calloc(3, ...) printed;
p[0] after malloc(sizeof(int)); the static counter called three times; free on a plain array; p[0] = 7 kept by
realloc. No uninitialized value is ever printed or claimed: it is shown as "?".
Worked examples: a global double, a local int, a local static char and double d[4] = {2.5} (values 0.0, ?, 0, 0.0);
malloc vs calloc of 4 ints and realloc to 6 (old values kept, new cells undefined); enum {RED, GREEN, BLUE} = 0, 1, 2
and enum {A = 5, B, C} = 5, 6, 7.
Every defined value is computed here, and checked by compiling the C with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_c_traps as ct
from w_code import cc


def prog(body, top=""):
    return "#include <stdio.h>\n#include <stdlib.h>\n" + top + "int main(void)\n{\n" + body + "\n    return 0;\n}\n"


# ---------------------------------------------------------------- data (verified)
r = wc.c_run("#include <stdio.h>\ndouble total;\nvoid f(void)\n{\n    static char mark;\n    double d[4] = {2.5};\n"
             '    printf("%.1f %d %.1f %.1f %.1f", total, mark, d[0], d[1], d[3]);\n}\nint main(void) { f(); return 0; }\n')
assert r is None or r.split() == ["0.0", "0", "2.5", "0.0", "0.0"]

r = wc.c_run(prog('    int *b = calloc(4, sizeof(int)), k;\n    b[0] = 3;\n    b = realloc(b, 6 * sizeof(int));\n'
                  '    for (k = 0; k < 4; k++) printf("%d ", b[k]);\n    free(b);'))
assert r is None or r.split() == ["3", "0", "0", "0"]      # old cells kept; cells 4, 5 are not read

COLORS = {"RED": 0, "GREEN": 1, "BLUE": 2}
ABC = {"A": 5, "B": 6, "C": 7}
assert list(COLORS.values()) == list(range(3)) and list(ABC.values()) == [5 + k for k in range(3)]
r = wc.c_run(prog('    printf("%d %d %d %d %d", RED, GREEN, BLUE, B, C);',
                  "enum color { RED, GREEN, BLUE };\nenum abc { A = 5, B, C };\n"))
assert r is None or r.split() == ["0", "1", "2", "6", "7"]

# exam 21B-A-Q4a
Q = BANK["21B-A-Q4a"]
assert Q["correctId"] == "c" and "enum" in {o["id"]: o["value"] for o in Q["options"]}["c"]
assert "malloc" in {o["id"]: o["value"] for o in Q["options"]}["e"]
OPTS = [("a", f"מקומי {cc('int x;')}"), ("b", f"מקומי {cc('int *p;')}"), ("c", f"קבועים של {cc('enum')}"),
        ("d", f"משתנה בקרה ב-{cc('for( ; i<n; i++)')}"), ("e", f"איברים מ-{cc('malloc')}"), ("f", "אף תשובה")]
assert [o["id"] for o in Q["options"]] == [k for k, _ in OPTS]

# ---------------------------------------------------------------- stage pieces
EX1 = """double total;

void f(void)
{
    int k;
    static char mark;
    double d[4] = {2.5};
}"""
EX2 = """int *a = malloc(4 * sizeof(int));
int *b = calloc(4, sizeof(int));
b[0] = 3;
b = realloc(b, 6 * sizeof(int));"""
EX3 = """enum color { RED, GREEN, BLUE };
enum abc { A = 5, B, C };"""
ML, CL, RL = "מָאלוֹק", "קָאלוֹק", "רִיאָלוֹק"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נשאל שאלה אחת: מה יש במשתנה שלא נתנו לו ערך?"),
    P("נעבור על כל סוגי המשתנים, על שלוש פונקציות ההקצאה, ונפתור שאלה ממבחן.", hold=0.4),
], stage='<div class="kicker">T07 · מלכודות C</div><h1>אתחול והקצאה</h1>'
         '<p>מה הערך ההתחלתי של כל סוג משתנה, ומה ההבדל בין malloc, calloc ו-realloc.</p>', layout="title")

kinds = Scene("kinds", "ערך התחלתי", [
    P("כאן ארבעה משתנים, ואף אחד מהם לא קיבל ערך במפורש. מה יש בכל אחד?", do=show("k-wrap")),
    P("משתנה גלובלי, שמוגדר מחוץ לכל פונקציה, מאותחל לאפס. תמיד.", do=show("k-code-h1", "k-tab-r0")),
    P("משתנה מקומי רגיל, בתוך פונקציה, לא מאותחל. יש בו מה שהיה במקום הזה בזיכרון.",
      do=hide("k-code-h1") + show("k-code-h5", "k-tab-r1")),
    P("לערך כזה קוראים זבל. אסור לקרוא אותו, ואי אפשר לדעת מראש מה ייצא.", do=show("k-t")),
    P("אבל אם כותבים לפניו סְטָטִיק, הוא מתנהג כמו גלובלי: מאותחל לאפס, פעם אחת.",
      do=hide("k-code-h5") + show("k-code-h6", "k-tab-r2")),
    P("ומערך עם אתחול חלקי? האיבר הראשון שתיים וחצי, וכל השאר מקבלים אפס. גם במערך מקומי.",
      do=hide("k-code-h6") + show("k-code-h7", "k-tab-r3")),
    P("הכלל: ברגע שכתבתם אתחול, כל מה שלא הזכרתם הוא אפס. בלי אתחול בכלל, מקומי הוא זבל.",
      do=hide("k-code-h7") + show("k-c1"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="k-wrap" class="h">{wc.code("k-code", EX1, size=32)}</div>'
         + ct.table("k-tab", ["משתנה", "ערך התחלתי"],
                    [[cc("total"), "0.0"], [cc("k"), "? זבל"], [cc("mark"), "0"], [cc("d[1..3]"), "0.0"]], size=28)
         + '</div>',
   panel=st.card("k-t", "trap", "⚠️ מקומי בלי אתחול: ערך לא מוגדר")
         + st.card("k-c1", "rule", "🔑 גלובלי, static ושאר מערך מאותחל: אפס"))

alloc = Scene("alloc", "שלוש הקצאות", [
    P("ומה עם זיכרון שמקצים בזמן ריצה? כאן יש שלוש פונקציות, וכל אחת מתנהגת אחרת.", do=show("m-wrap")),
    P(f"{cc('malloc')} מקצה בתים, ולא נוגעת בהם. ארבעת התאים לא מוגדרים.",
      say=f"{ML} מקצה בתים, ולא נוגעת בהם. ארבעת התאים לא מוגדרים.", do=show("m-code-h1", "m-a")),
    P(f"{cc('calloc')} מקצה ומאפסת. ארבעת התאים הם אפס.",
      say=f"{CL} מקצה ומאפסת. ארבעת התאים הם אפס.", do=hide("m-code-h1") + show("m-code-h2", "m-b")),
    P("שמים שלוש בתא הראשון.", do=hide("m-code-h2", "m-bc-v0-0") + show("m-code-h3", "m-bc-v0-1")),
    P(f"ו-{cc('realloc')} מגדילה לשישה תאים. התוכן הקיים נשמר, גם אם הבלוק עבר לכתובת אחרת.",
      say=f"ו{RL} מגדילה לשישה תאים. התוכן הקיים נשמר, גם אם הבלוק עבר לכתובת אחרת.",
      do=hide("m-code-h3") + show("m-code-h4", "m-b4", "m-b5", "m-c1")),
    P("אבל שני התאים החדשים לא מאותחלים. היא לא מאפסת, אפילו כשהמקור הגיע מקָאלוֹק.", do=show("m-c2")),
    P(f"ולכן שומרים את התוצאה בחזרה במצביע: הכתובת יכולה להשתנות.", do=hide("m-code-h4"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="m-wrap" class="h">{wc.code("m-code", EX2, size=30)}</div>'
         + f'<div id="m-a" class="h ct-row"><span class="ct-conl">a</span>{ct.cells("m-ac", ["?"] * 4, idx=False, small=True)}</div>'
         + f'<div id="m-b" class="h ct-row"><span class="ct-conl">b</span>'
         + ct.cells("m-bc", [["0", "3"], "0", "0", "0"], idx=False, small=True)
         + f'<div id="m-b4" class="h">{ct.cells("m-n4", ["?"], idx=False, small=True)}</div>'
         + f'<div id="m-b5" class="h">{ct.cells("m-n5", ["?"], idx=False, small=True)}</div></div></div>',
   panel=st.card("m-c1", "rule", f"🔑 {cc('realloc')} שומרת את התוכן הקיים")
         + st.card("m-c2", "trap", "⚠️ התאים החדשים לא מאותחלים"))

enum = Scene("enum", "קבועי enum", [
    P("ויש דבר אחד שמקבל ערך לבד, בלי שום אתחול: הקבועים של טיפוס אִינוּם.", do=show("n-wrap")),
    P("אִינוּם נותן שמות למספרים שלמים. אם לא כתבנו ערכים, הראשון הוא אפס, וכל אחד גדול באחד מהקודם.",
      do=show("n-code-h1", "n-s-s0")),
    P("לכן אדום הוא אפס, ירוק אחת וכחול שתיים.", hold=0.2),
    P("ואם נותנים ערך לאחד מהם, הספירה ממשיכה ממנו: חמש, שש ושבע.", do=hide("n-code-h1") + show("n-code-h2", "n-s-s1")),
    P("שימו לב: אלה לא משתנים שאולי יש בהם זבל. אלה קבועים, והערך שלהם קבוע כבר בזמן ההידור.",
      do=hide("n-code-h2") + show("n-c1"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="n-wrap" class="h">{wc.code("n-code", EX3, size=32)}</div>'
         + ct.steps("n-s", ["RED = 0,  GREEN = 1,  BLUE = 2", "A = 5,  B = 6,  C = 7"], size=32) + '</div>',
   panel=st.card("n-c1", "rule", f"🔑 קבועי {cc('enum')}: מאפס ועולים באחד, לבד"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מה מאותחל כברירת מחדל? נעבור על האפשרויות אחת אחת.", do=show("e-q")),
    P("משתנה שלם מקומי: לא מאותחל, זבל.", do=show("e-x-a")),
    P("מצביע מקומי: אותו דבר בדיוק. מצביע הוא משתנה מקומי כמו כל משתנה, ולכן הוא זבל ולא נָאל.", do=show("e-x-b")),
    P("משתנה הבקרה של הלולאה, כשהחלק הראשון שלה ריק: הוא סתם משתנה מקומי. אם לא אתחלנו אותו, הוא זבל.",
      do=show("e-x-d")),
    P("איברים שהוקצו במָאלוֹק: ראינו שהיא לא נוגעת בהם. לא מוגדרים.", do=show("e-x-e")),
    P("ונשארו קבועי האִינוּם. הם מקבלים ערכים לבד: אפס, אחת, שתיים וכן הלאה. זו התשובה.", do=show("e-ok-c")),
    P("והמלכודת: מצביע מקומי לא מתחיל בנָאל. מי שבודק אותו מול נָאל בלי לאתחל, בודק זבל.", do=show("e-t"), hold=0.4),
], stage=f'<div class="qstem h" id="e-q"><span class="qid">{Q["id"]}</span>מה מאותחל כברירת המחדל?</div>'
         + st.options("e", OPTS),
   panel=st.card("e-t", "trap", f"⚠️ {cc('int *p;')} מקומי אינו {cc('NULL')}: הוא זבל"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: גלובלי וסְטָטִיק מאותחלים לאפס. מקומי רגיל הוא זבל, וגם מצביע מקומי.", do=show("r-1")),
    P("במערך עם אתחול חלקי, כל השאר אפס.", do=show("r-2")),
    P("מָאלוֹק לא מאפסת, קָאלוֹק מאפסת, ורִיאָלוֹק שומרת את מה שהיה ולא מאתחלת את החדש.", do=show("r-3")),
    P("וקבועי אִינוּם מקבלים ערכים לבד, מאפס. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="ct-stack">' + ct.table("r-tab", ["סוג", "ערך התחלתי"],
                                             [["גלובלי / static", "0"], ["מקומי", "?"], ["malloc", "?"],
                                              ["calloc", "0"], ["enum", "0, 1, 2, ..."]],
                                             hidden=False, size=30, ltr_cols=()) + '</div>',
   panel=st.card("r-1", "rule", "🔑 גלובלי/static: 0. מקומי: זבל")
         + st.card("r-2", "rule", "🔑 אתחול חלקי: השאר 0")
         + st.card("r-3", "rule", "🔑 malloc ?, calloc 0, realloc שומרת")
         + st.card("r-4", "rule", f"🔑 {cc('enum')}: 0, 1, 2, …"))

VIDEO = Video("T07", "c_traps", "אתחול והקצאה", [title, kinds, alloc, enum, exam, recap], bank={"21B-A-Q4a": "c"})
