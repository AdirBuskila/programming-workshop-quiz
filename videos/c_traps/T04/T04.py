# -*- coding: utf-8 -*-
"""T04 · sizeof — video script (build: tools/video/vid.py T04).

Source: courses/c_traps/C04.js (lesson + goal). Exam anchor: 21B-A-Q5 (bonus output question:
sizeof"|0\\0/00\\0/0|" is 11: 12 symbols, two of them the escape \\0, so 10 characters plus the terminator), an open
question (bank key None) that no guided quiz uses. The plan's candidate 22B-B-Q4b is about *a[i] and *(*(a+i)+i) on
a 2-D array, not sizeof, so it was not used; 21B-A-Q5 (listed by the plan for T06, where it does not fit: it has no
file in it) is the sizeof question.
The exam passes sizeof (a size_t) straight to %d; the video prints with (int) in its own code, and says the exam's
answer is the count 11.
Avoided on purpose: every C04 quiz case — sizeof "hello", char s[10] = "abc" with sizeof/strlen, sizeof a / sizeof a[0]
of int a[10], sizeof(i++), sizeof of an array parameter (C04-Q5 asks exactly that: the plan's second example was dropped
for it), and sizeof "abc"[1]. Nothing about the boss item 19B-A-Q5 (sizeof"sizeof"[i]).
Worked examples: char w[] = "code" (sizeof 5, strlen 4); char t[] = "a\\tb\\0c" (sizeof 6, strlen 3).
Every printed value is computed here, and checked by compiling the C with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_c_traps as ct
from w_code import cc


def prog(body):
    return "#include <stdio.h>\n#include <string.h>\nint main(void)\n{\n" + body + "\n    return 0;\n}\n"


def chars(lit_src):
    """the characters of a C string literal body (only the escapes used here), plus the terminator"""
    esc = {"0": "\0", "t": "\t", "n": "\n", "\\": "\\"}
    out, i = [], 0
    while i < len(lit_src):
        if lit_src[i] == "\\":
            out.append(esc[lit_src[i + 1]])
            i += 2
        else:
            out.append(lit_src[i])
            i += 1
    return out + ["\0"]


def strlen(cs):
    return cs.index("\0")


# ---------------------------------------------------------------- data (verified)
W = chars("code")
assert (len(W), strlen(W)) == (5, 4)
r = wc.c_run(prog('    char w[] = "code";\n    printf("%d %d", (int)sizeof w, (int)strlen(w));'))
assert r is None or r.split() == ["5", "4"]

T_SRC = r"a\tb\0c"
T = chars(T_SRC)
assert (len(T_SRC), len(T), strlen(T)) == (7, 6, 3)
r = wc.c_run(prog('    char t[] = "a\\tb\\0c";\n    printf("%d %d", (int)sizeof t, (int)strlen(t));'))
assert r is None or r.split() == ["6", "3"]

# exam 21B-A-Q5
Q = BANK["21B-A-Q5"]
LIT = r"|0\0/00\0/0|"
assert "correctId" not in Q and 'sizeof"' + LIT + '"' in Q["question"] and "11" in Q["solution"]
E = chars(LIT)
assert len(LIT) == 12 and LIT.count("\\0") == 2 and len(E) - 1 == 10 and len(E) == 11
assert strlen(E) == 2                                   # the strlen trap: stops at the first \0
r = wc.c_run(prog('    printf("%d", (int)sizeof"' + LIT + '");'))
assert r is None or r == "11"

# ---------------------------------------------------------------- stage pieces
EX1 = """char w[] = "code";
printf("%d ", (int)sizeof w);
printf("%d", (int)strlen(w));"""
EX2 = """char t[] = "a\\tb\\0c";
printf("%d ", (int)sizeof t);
printf("%d", (int)strlen(t));"""
EXAM = """void main()
{
    printf("%d\\n", sizeof"|0\\0/00\\0/0|");
}"""
SZ, SL = "סַייז אוֹף", "סְטְר לֶן"


def shown(c):
    return {"\0": "\\0", "\t": "\\t"}.get(c, c)


# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את סַייז אוֹף: כמה בתים תופס משתנה, מערך או מחרוזת."),
    P("נראה במה הוא שונה מאורך של מחרוזת, ונפתור שאלת בונוס ממבחן.", hold=0.4),
], stage='<div class="kicker">T04 · מלכודות C</div><h1>sizeof</h1>'
         '<p>לחשב sizeof של מערכים ושל מחרוזות קבועות, ולהבחין בינו לבין strlen.</p>', layout="title")

idea = Scene("idea", "שני מדדים", [
    P(f"{cc('sizeof')} הוא אופרטור, לא פונקציה. הוא נותן את הגודל בבתים, ומחושב כבר בזמן ההידור.",
      say=f"{SZ} הוא אופרטור, לא פונקציה. הוא נותן את הגודל בבתים, ומחושב כבר בזמן ההידור.", do=show("i-c1")),
    P(f"{cc('strlen')} היא פונקציה שרצה בזמן הריצה, וסופרת תווים עד שהיא פוגשת תו סיום.",
      say=f"{SL} היא פונקציה שרצה בזמן הריצה, וסופרת תווים עד שהיא פוגשת תו סיום.", do=show("i-c2")),
    P("תו אחד תופס בית אחד. לכן במערך תווים, הגודל בבתים הוא מספר התאים.", hold=0.2),
    P("נראה את זה על דוגמה. המערך מאותחל במחרוזת קוֹד, בלי גודל בסוגריים.", do=show("i-wrap", "i-w")),
    P("המהדר קובע את הגודל לבד: ארבע אותיות, ועוד תו סיום שהוא מוסיף. חמישה תאים.", do=show("i-w-r4")),
    P(f"לכן {cc('sizeof w')} הוא חמש: כל המערך, כולל תו הסיום.", say=f"לכן {SZ} של המערך הוא חמש: כל המערך, כולל תו הסיום.",
      do=hide("i-w-r4") + show("i-code-h2", "i-out-o0")),
    P(f"ו-{cc('strlen(w)')} הוא ארבע: הוא עוצר בתו הסיום, ולא סופר אותו.",
      say=f"ו{SL} של המערך הוא ארבע: הוא עוצר בתו הסיום, ולא סופר אותו.",
      do=hide("i-code-h2") + show("i-code-h3", "i-out-o1", "i-w-x4")),
    P("זה ההבדל: סַייז אוֹף מודד את הזיכרון, והאורך מודד את הטקסט.", do=hide("i-code-h3") + show("i-c3"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="i-wrap" class="h">{wc.code("i-code", EX1, size=34)}</div>'
         + ct.cells("i-w", [shown(c) for c in W], hidden=True) + ct.console("i-out", ["5", " 4"]) + '</div>',
   panel=st.card("i-c1", "ex", f"{cc('sizeof')}: בתים, בזמן ההידור")
         + st.card("i-c2", "ex", f"{cc('strlen')}: תווים עד {cc(chr(39) + chr(92) + '0' + chr(39))}, בזמן הריצה")
         + st.card("i-c3", "rule", "🔑 sizeof = זיכרון, כולל תו הסיום. strlen = טקסט, בלעדיו"))

esc = Scene("escape", "תווים מיוחדים", [
    P("עכשיו מחרוזת עם לוכסנים הפוכים. כאן רוב הטעויות.", do=show("t-wrap")),
    P("בקוד המקור יש שבעה סימנים בין המרכאות. אבל לוכסן הפוך עם האות שאחריו הם תו אחד.", do=show("t-src")),
    P("לוכסן טי הוא תו טאב, ולוכסן אפס הוא תו הסיום. כל אחד מהם תופס תא אחד.", do=show("t-cells")),
    P("לכן יש חמישה תווים: אֵיי, טאב, בִּי, אפס וסִי. ועוד תו סיום בסוף: שישה תאים.", do=show("t-cells-r5")),
    P(f"{cc('sizeof t')} הוא שש. הוא לא מתעניין בתוכן, רק בגודל המערך.", say=f"{SZ} של המערך הוא שש. הוא לא מתעניין בתוכן, רק בגודל המערך.",
      do=hide("t-cells-r5") + show("t-code-h2", "t-out-o0")),
    P("והאורך? הוא עוצר באפס הראשון שהוא פוגש, באמצע המחרוזת. לפניו שלושה תווים.",
      do=hide("t-code-h2") + show("t-code-h3", "t-cells-r3", "t-out-o1", "t-cells-x3", "t-cells-x4", "t-cells-x5")),
    P("הסִי שאחרי האפס קיים בזיכרון, אבל לפונקציות של מחרוזות הוא כבר לא חלק מהטקסט.",
      do=hide("t-code-h3", "t-cells-r3") + show("t-c1"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="t-wrap" class="h">{wc.code("t-code", EX2, size=34)}</div>'
         + ct.cells("t-cells", [shown(c) for c in T], hidden=True) + ct.console("t-out", ["6", " 3"]) + '</div>',
   panel=st.card("t-src", "ex", f"7 סימנים בקוד: {cc(T_SRC)}")
         + st.card("t-c1", "rule", f"🔑 {cc(chr(92) + 't')} ו-{cc(chr(92) + '0')}: תו אחד כל אחד. strlen עוצר ב-{cc(chr(92) + '0')} הראשון"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלת בונוס ממבחן: מה מדפיסה התוכנית? יש בה רק שורה אחת.", do=show("e-wrap")),
    P(f"{cc('sizeof')} מקבל כאן מחרוזת קבועה. השאלה היא כמה בתים היא תופסת.",
      say=f"{SZ} מקבל כאן מחרוזת קבועה. השאלה היא כמה בתים היא תופסת.", do=show("e-code-h3")),
    P("נספור. בין המרכאות יש שנים עשר סימנים.", do=show("e-s-s0")),
    P("אבל פעמיים מופיע לוכסן הפוך ואחריו אפס. כל זוג כזה הוא תו אחד: תו הסיום.", do=show("e-cells", "e-cells-r2", "e-cells-r6")),
    P("ושימו לב: האפסים בלי לוכסן הם התו אפס, ספרה רגילה שאפשר להדפיס.", do=hide("e-cells-r2", "e-cells-r6") + show("e-cells-r1", "e-cells-r4", "e-cells-r5", "e-cells-r8")),
    P("לכן בין המרכאות יש עשרה תווים.", do=hide("e-cells-r1", "e-cells-r4", "e-cells-r5", "e-cells-r8") + show("e-s-s1")),
    P("ובסוף כל מחרוזת קבועה המהדר מוסיף עוד תו סיום משלו. אחד עשר תאים.", do=show("e-cells-r10", "e-s-s2")),
    P("כל תו הוא בית אחד, ולכן מודפס אחת עשרה.", do=hide("e-cells-r10") + show("e-out-o0"), hold=0.3),
    P("והמלכודות: מי שסופר כל לוכסן כסימן נפרד, יגיע לשלוש עשרה.", do=show("e-t1")),
    P("מי שעוצר בתו הסיום הראשון, כמו האורך, יקבל שתיים. ומי ששוכח את תו הסיום של המהדר, עשר.", do=show("e-t2")),
    P("סַייז אוֹף לא עוצר באמצע: הוא סופר את כל המערך, כולל כל תו סיום.", do=show("e-ok"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="e-wrap" class="h">{wc.code("e-code", EXAM, size=32)}</div>'
         + ct.cells("e-cells", [shown(c) for c in E], hidden=True, size=30, small=True)
         + ct.steps("e-s", ["|0\\0/00\\0/0|  ->  12",
                            "12 - 2  =  10       (\\0  \\0)",
                            "10 + 1  =  11       (+ \\0)"], size=28)
         + ct.console("e-out", ["11"]) + '</div>',
   panel=f'<div class="qstem"><span class="qid">{Q["id"]}</span>מהו הפלט של התוכנית? נמקו.</div>'
         + st.card("e-t1", "trap", f"⚠️ {cc(chr(92) + '0')} הוא תו אחד, לא שניים")
         + st.card("e-t2", "trap", "⚠️ לא עוצרים ב-\\0 הראשון, ולא שוכחים את תו הסיום שבסוף")
         + st.card("e-ok", "rule", "🔑 10 תווים + תו סיום = 11 בתים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: סַייז אוֹף נותן גודל בבתים, בזמן ההידור, והוא סופר את כל המערך.", do=show("r-1")),
    P("מחרוזת קבועה תופסת את כל התווים שלה, ועוד תו סיום אחד שהמהדר מוסיף.", do=show("r-2")),
    P("לוכסן הפוך עם האות שאחריו הוא תו אחד.", do=show("r-3")),
    P("והאורך סופר רק עד תו הסיום הראשון, ובלעדיו. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="ct-stack">' + ct.cells("r-c", [shown(c) for c in W]) + '</div>',
   panel=st.card("r-1", "rule", "🔑 sizeof: בתים, כל המערך")
         + st.card("r-2", "rule", "🔑 מחרוזת קבועה: תווים + תו סיום")
         + st.card("r-3", "rule", f"🔑 {cc(chr(92) + 'n')}, {cc(chr(92) + 't')}, {cc(chr(92) + '0')}: תו אחד כל אחד")
         + st.card("r-4", "trap", "⚠️ strlen עוצר ב-\\0 הראשון ולא סופר אותו"))

VIDEO = Video("T04", "c_traps", "sizeof", [title, idea, esc, exam, recap], bank={"21B-A-Q5": None})
