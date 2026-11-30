# -*- coding: utf-8 -*-
"""T08 · מבנים, איחוד וטווח — video script (build: tools/video/vid.py T08).

Source: courses/c_traps/C08.js (lesson + goal). Exam anchor: 23B-A-Q4 (output of a program with globals x = 30,
y = 0, f1(int x), f2(int y) and the chained assignments x = y = 10 / x = y = 15), an open question (bank key None) that
no guided quiz uses. It is a scope question; C08-Q4 (one global x, f(int x) called with 1, "2 10") teaches the same
rule on different code, and the video does not trace C08-Q4. The plan's alternative 19S-B-Q4a (struct vs union MCQ) is
not used: its key is the union rule the scene states, and it is a one-line answer.
Avoided on purpose: every C08 quiz case — struct S {int a; int *p} copied and written through p, struct T {int v[2]}
copied, union {int a; int b} written 5 then 8, the inner-block x, and the preprocessor/typedef question (also the boss
item 19S-A-Q4d), so preprocessor directives are not discussed. The union is taught with a memory picture only:
no value read through another field is claimed (reading an int field after writing a double one is not portable).
Worked examples: struct pt {int x, y;} copied and changed (prints "1 9"); struct vs union memory picture.
Every printed value is computed here, and checked by compiling the C with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_c_traps as ct
from w_code import cc

# ---------------------------------------------------------------- data (verified)
r = wc.c_run("#include <stdio.h>\nstruct pt { int x, y; };\nint main(void)\n{\n    struct pt a = {1, 2}, b = a;\n"
             '    b.x = 9;\n    printf("%d %d", a.x, b.x);\n    return 0;\n}\n')
assert r is None or r.split() == ["1", "9"]

# exam 23B-A-Q4: a Python mirror of the scopes
Q = BANK["23B-A-Q4"]
assert "correctId" not in Q and "void f1(int x)" in Q["question"] and "void f2(int y)" in Q["question"]
assert "x = y = 10;" in Q["question"] and "x = y = 15;" in Q["question"] and "int x = 30, y = 0;" in Q["question"]
G = {"x": 30, "y": 0}
OUT = []
G["y"] = 5                                         # main: no locals, so the globals
fx = 20                                            # f1(20): parameter x hides the global x; y is global
OUT.append(f"x={fx},y={G['y']}")
fx = G["y"] = 10                                   # x = y = 10: the parameter and the GLOBAL y
fy = G["y"]                                        # f2(y): parameter y is a copy of the global y (10)
OUT.append(f"x={G['x']},y={fy}")
G["x"] = fy = 15                                   # x = y = 15: the GLOBAL x and the parameter
OUT.append(f"x={G['x']},y={G['y']}")
assert OUT == ["x=20,y=5", "x=30,y=10", "x=15,y=10"]
assert all(line in Q["solution"] for line in OUT)
src = Q["question"].split("```c\n")[1].split("```")[0]
r = wc.c_run(src)
assert r is None or r.split() == OUT

# ---------------------------------------------------------------- stage pieces
EX1 = """struct pt { int x, y; };
struct pt a = {1, 2}, b = a;
b.x = 9;
printf("%d %d", a.x, b.x);"""
EXAM = """int x = 30, y = 0;
void f1(int x)
{
    printf("x=%d,y=%d\\n", x, y);
    x = y = 10;
}
void f2(int y)
{
    printf("x=%d,y=%d\\n", x, y);
    x = y = 15;
}
int main()
{
    y = 5;
    f1(20);
    f2(y);
    printf("x=%d,y=%d\\n", x, y);
    return 0;
}"""


def mem(pfx, label, rows):
    """a struct/union memory picture: rows of (field, width_px, x_px)"""
    boxes = "".join(f'<div class="ct-box" style="position:absolute;left:{x}px;top:{40 + k * 0}px;width:{w}px;height:70px">'
                    f'<b class="ct-val" style="line-height:70px;font-size:28px">{f}</b></div>' for k, (f, w, x) in enumerate(rows))
    return (f'<div id="{pfx}" class="h" style="position:relative;width:520px;height:120px;font-family:Consolas,monospace">'
            f'<span class="ct-conl" style="position:absolute;left:0;top:0">{label}</span>{boxes}</div>')


# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נראה מה קורה כשמעתיקים מבנה, איך איחוד שומר את השדות שלו, ומי מסתיר את מי כשיש שני משתנים באותו שם."),
    P("ובסוף נפתור שאלה ממבחן שכולה טווח של משתנים.", hold=0.4),
], stage='<div class="kicker">T08 · מלכודות C</div><h1>מבנים, איחוד וטווח</h1>'
         '<p>העתקת מבנה, כתיבה לאיחוד, והסתרת משתנה גלובלי.</p>', layout="title")

copy = Scene("copy", "העתקת מבנה", [
    P("מבנה של נקודה, עם שני שדות. המבנה בִּי מאותחל מהמבנה אֵיי.", do=show("c-wrap", "c-code-h2")),
    P("השמה של מבנה מעתיקה את כל השדות, ערך אחרי ערך. בִּי הוא עותק נפרד.", do=show("c-a", "c-b")),
    P("עכשיו משנים את השדה אִקְס של בִּי לתשע.", do=hide("c-code-h2", "c-bc-v0-0") + show("c-code-h3", "c-bc-v0-1")),
    P("אֵיי לא השתנה: אחת. ובִּי: תשע. מודפס אחת, ואז תשע.", do=hide("c-code-h3") + show("c-code-h4", "c-out-o0", "c-out-o1")),
    P("והזהירות היחידה: שדה שהוא מצביע מועתק ככתובת. שני המבנים מצביעים אז לאותו מקום.", do=show("c-t"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="c-wrap" class="h">{wc.code("c-code", EX1, size=32)}</div>'
         + f'<div class="ct-row"><div id="c-a" class="h ct-row"><span class="ct-conl">a</span>{ct.cells("c-ac", ["1", "2"], idx=False)}</div>'
         + f'<div id="c-b" class="h ct-row"><span class="ct-conl">b</span>{ct.cells("c-bc", [["1", "9"], "2"], idx=False)}</div></div>'
         + ct.console("c-out", ["1", " 9"]) + '</div>',
   panel=st.card("c-c", "rule", "🔑 השמת מבנה: עותק של כל השדות")
         + st.card("c-t", "trap", "⚠️ שדה מצביע מועתק ככתובת: אותו מקום"))
copy.phrases[1].do += show("c-c")

union = Scene("union", "מבנה מול איחוד", [
    P("איחוד נכתב כמעט כמו מבנה. ההבדל הוא איפה השדות יושבים בזיכרון.", do=show("u-s")),
    P("במבנה, לכל שדה יש מקום משלו, אחד אחרי השני. אפשר לשמור בכולם ערכים בבת אחת.", do=show("u-c1")),
    P("באיחוד, כל השדות מתחילים באותה כתובת ומשתפים את אותו מקום. הגודל שלו הוא גודל השדה הגדול.",
      do=show("u-u", "u-c2")),
    P("לכן כתיבה לשדה אחד דורסת את השדות האחרים. רק השדה שנכתב אחרון מחזיק ערך שאפשר לסמוך עליו.", do=show("u-t")),
    P("איחוד שימושי כשבכל רגע צריך רק אחד מכמה סוגי ערכים, וחוסכים זיכרון.", hold=0.4),
], stage='<div class="ct-stack">'
         + mem("u-s", "struct { int n; double d; }", [("n", 140, 0), ("d", 280, 150)])
         + mem("u-u", "union { int n; double d; }", [("d", 280, 0), ("n", 140, 0)]) + '</div>',
   panel=st.card("u-c1", "ex", "מבנה: מקום נפרד לכל שדה")
         + st.card("u-c2", "rule", "🔑 איחוד: כל השדות באותו מקום")
         + st.card("u-t", "trap", "⚠️ באיחוד, הכתיבה האחרונה דורסת את כל השאר"))

scope = Scene("scope", "מי מסתיר את מי", [
    P("ועכשיו טווח. משתנה גלובלי מוכר בכל התוכנית, אלא אם מישהו מסתיר אותו.", do=show("s-c1")),
    P("פרמטר או משתנה מקומי באותו שם מסתירים את הגלובלי בתוך הפונקציה. שם, השם מתייחס למשתנה הפנימי.", do=show("s-c2")),
    P("ופרמטר הוא עותק: שינוי שלו לא משנה את מה שהעבירו לפונקציה.", do=show("s-c3")),
    P("אבל שם שאין לו הסתרה בפונקציה, מתייחס לגלובלי. ושינוי שלו משנה את הגלובלי לכולם.", do=show("s-c4"), hold=0.4),
], stage='<div class="ct-stack">' + ct.steps("s-s", ["int x;          /* global */", "void f(int x)   /* hides it */",
                                                    "{ x = 1; }      /* the copy */"], size=34, hidden_all=False) + '</div>',
   panel=st.card("s-c1", "ex", "גלובלי: מוכר בכל מקום")
         + st.card("s-c2", "rule", "🔑 אותו שם בפנים מסתיר את הגלובלי")
         + st.card("s-c3", "rule", "🔑 פרמטר הוא עותק")
         + st.card("s-c4", "trap", "⚠️ שם בלי הסתרה = הגלובלי, ושינוי שלו נשאר"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מה מדפיסה התוכנית? שני משתנים גלובליים, אִקְס ווַואי, ושתי פונקציות.", do=show("e-wrap")),
    P("במֵיין אין משתנים משלה, ולכן וַואי שווה חמש משנה את וַואי הגלובלי.", do=show("e-code-h14", "e-gy-v1")),
    P("קוראים לאֶף אחת עם עשרים. הפרמטר שלה נקרא אִקְס, והוא מסתיר את אִקְס הגלובלי.",
      do=hide("e-code-h14") + show("e-code-h15", "e-code-h2")),
    P("אבל וַואי לא מוגדר בה, ולכן זה וַואי הגלובלי: חמש. מודפס אִקְס עשרים, וַואי חמש.",
      do=hide("e-code-h15", "e-code-h2") + show("e-code-h4", "e-out-o0")),
    P("ההשמה הכפולה מתבצעת מימין לשמאל: וַואי הגלובלי מקבל עשר, והפרמטר אִקְס מקבל עשר. אִקְס הגלובלי לא נגע.",
      do=hide("e-code-h4", "e-gy-v1") + show("e-code-h5", "e-gy-v2")),
    P("עכשיו אֶף שתיים עם וַואי. הפרמטר וַואי מקבל עותק של הגלובלי: עשר.",
      do=hide("e-code-h5") + show("e-code-h16", "e-code-h7")),
    P("ואִקְס לא מוגדר בה, ולכן זה הגלובלי: עדיין שלושים. מודפס אִקְס שלושים, וַואי עשר.",
      do=hide("e-code-h16", "e-code-h7") + show("e-code-h9", "e-out-o1")),
    P("ההשמה כאן הפוכה: אִקְס הגלובלי מקבל חמש עשרה, והעותק וַואי מקבל חמש עשרה ונעלם בסוף הפונקציה.",
      do=hide("e-code-h9", "e-gx-v0") + show("e-code-h10", "e-gx-v1")),
    P("חזרה למֵיין: אִקְס הגלובלי חמש עשרה, ווַואי הגלובלי עשר.", do=hide("e-code-h10") + show("e-code-h17", "e-out-o2"), hold=0.3),
    P("המלכודת: לחשוב שאֶף אחת שינתה את אִקְס הגלובלי, או שאֶף שתיים שינתה את וַואי הגלובלי. כל אחת שינתה דווקא את השני.",
      do=hide("e-code-h17") + show("e-t")),
    P("בנימוק כותבים, לכל שם בכל פונקציה, אם הוא הפרמטר או הגלובלי.", do=show("e-ok"), hold=0.4),
], stage=f'<div id="e-wrap" class="h">{wc.code("e-code", EXAM, size=21)}</div>',
   panel=f'<div class="qstem"><span class="qid">{Q["id"]}</span>מהו הפלט? נמקו.</div>'
         + '<div class="ct-row">' + ct.var("e-gx", "x", ["30", "15"]) + ct.var("e-gy", "y", ["0", "5", "10"]) + '</div>'
         + '<div id="e-out" class="ct-con"><span class="ct-conl">פלט</span><span class="ct-cono">'
         + "".join(f'<span id="e-out-o{k}" class="h">{l}\n</span>' for k, l in enumerate(OUT)) + '</span></div>'
         + st.card("e-t", "trap", "⚠️ f1 שינתה את y הגלובלי, f2 את x הגלובלי")
         + st.card("e-ok", "rule", "🔑 לכל שם: פרמטר או גלובלי?"))
exam.phrases[0].do += show("e-gx-v0", "e-gy-v0")

recap = Scene("recap", "סיכום", [
    P("לסיכום: השמה של מבנה מעתיקה את כל השדות. העותק נפרד, חוץ ממצביעים שמועתקים ככתובת.", do=show("r-1")),
    P("באיחוד כל השדות חולקים מקום אחד, והכתיבה האחרונה קובעת.", do=show("r-2")),
    P("פרמטר או מקומי באותו שם מסתירים את הגלובלי, ופרמטר הוא עותק.", do=show("r-3")),
    P("ושם שלא הוסתר הוא הגלובלי, ושינוי שלו נשאר אחרי הפונקציה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="ct-stack">' + ct.steps("r-s", ["x=20,y=5", "x=30,y=10", "x=15,y=10"], size=36, hidden_all=False) + '</div>',
   panel=st.card("r-1", "rule", "🔑 העתקת מבנה: כל השדות, מצביע ככתובת")
         + st.card("r-2", "rule", "🔑 איחוד: מקום אחד, הכתיבה האחרונה")
         + st.card("r-3", "rule", "🔑 אותו שם בפנים מסתיר; פרמטר הוא עותק")
         + st.card("r-4", "trap", "⚠️ שם לא מוסתר = גלובלי"))

VIDEO = Video("T08", "c_traps", "מבנים, איחוד וטווח", [title, copy, union, scope, exam, recap], bank={"23B-A-Q4": None})
