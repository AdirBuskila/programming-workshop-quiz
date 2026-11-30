# -*- coding: utf-8 -*-
"""T02 · חילוק שלם ושארית — video script (build: tools/video/vid.py T02).

Source: courses/c_traps/C02.js (lesson + goal). Exam part: an ORIGINAL "בסגנון מבחן" output question (bank={}):
a loop over i = -5, -2, 1, 4 that sums i / 3 + i % 3 (C prints -2; rounding down instead of toward zero gives 2).
Why not the plan's anchor 20B-B-Q5: it is not an integer-division question (escape sequences, strlen, casting an
address to int and pow), its official answer holds only on a 32-bit system (on 64 bits the cast truncates the address
and the program crashes), and it is a structural twin of 19S-A-Q5. No other bank question on integer division is
free: 25B-B-Q6 (characters divided by '/') is a boss-quiz item.
Avoided on purpose: every C02 quiz case — 7/2 and -7/2, -7 % 3, double x = 5/2, 1/2 + 1/2.0, 10/4*4, and the array
{5, 5/5, 5/5/5, 7} with a loop that stops at 0. The plan's "-7 / 2" is exactly C02-Q1, so the examples use 9 and 4.
Worked examples: 9/4, -9/4, 9%4, -9%4, 9%-4 with the identity (a/b)*b + a%b == a; 7 / 2 * 2.0 vs 7 / 2.0 * 2.
Every printed value is computed here (a Python mirror of C's truncating division) and checked with clang when present.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_code as wc
import w_c_traps as ct
from w_code import cc


# ---------------------------------------------------------------- data (verified)
def cdiv(a, b):
    """C's integer division: truncates toward zero (C99)"""
    q = abs(a) // abs(b)
    return q if (a >= 0) == (b > 0) else -q


def cmod(a, b):
    return a - cdiv(a, b) * b


def prog(body):
    return "#include <stdio.h>\nint main(void)\n{\n" + body + "\n    return 0;\n}\n"


DIV = [(9, 4), (-9, 4), (9, -4)]
assert [cdiv(a, b) for a, b in DIV] == [2, -2, -2]
assert [cmod(a, b) for a, b in DIV] == [1, -1, 1]
assert all(cdiv(a, b) * b + cmod(a, b) == a for a, b in DIV)
assert (-9) // 4 == -3 and (-9) % 4 == 3                 # Python floors: the wrong model for C
r = wc.c_run(prog('    printf("%d %d %d %d %d", 9 / 4, -9 / 4, 9 % 4, -9 % 4, 9 % -4);'))
assert r is None or r == "2 -2 1 -1 1"

A1 = cdiv(7, 2) * 2.0
A2 = 7 / 2.0 * 2
assert (A1, A2) == (6.0, 7.0)
r = wc.c_run(prog('    printf("%.1f %.1f", 7 / 2 * 2.0, 7 / 2.0 * 2);'))
assert r is None or r == "6.0 7.0"

# the original exam-style question
I = list(range(-5, 6, 3))
assert I == [-5, -2, 1, 4]
TERMS = [cdiv(i, 3) + cmod(i, 3) for i in I]
assert [(cdiv(i, 3), cmod(i, 3)) for i in I] == [(-1, -2), (0, -2), (0, 1), (1, 1)]
assert TERMS == [-3, -2, 1, 2]
SUMS = [sum(TERMS[:k + 1]) for k in range(4)]
assert SUMS == [-3, -5, -4, -2]
WRONG = sum(i // 3 + i % 3 for i in I)                    # rounding down (Python's // and %)
assert WRONG == 2 and WRONG != SUMS[-1]
EXQ = """int i, s = 0;
for (i = -5; i <= 5; i += 3)
    s += i / 3 + i % 3;
printf("%d", s);"""
r = wc.c_run(prog(EXQ))
assert r is None or r == "-2"

# ---------------------------------------------------------------- stage pieces
EX2 = """printf("%.1f ", 7 / 2 * 2.0);
printf("%.1f",  7 / 2.0 * 2);"""

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נראה איך שפת סי מחלקת מספרים שלמים, ומה קורה לשארית כשהמספר שלילי."),
    P("ובסוף נפתור שאלה בסגנון מבחן, עם המלכודת הכי נפוצה בה.", hold=0.4),
], stage='<div class="kicker">T02 · מלכודות C</div><h1>חילוק שלם ושארית</h1>'
         '<p>לחשב חילוק ושארית של שלמים, גם שליליים, ולהבחין מתי החילוק שלם ומתי ממשי.</p>', layout="title")

idea = Scene("idea", "חילוק שלם", [
    P("כששני הצדדים של החילוק הם מספרים שלמים, גם התוצאה היא מספר שלם.", do=show("i-s-s0")),
    P(f"תשע חלקי ארבע הם שתיים ורבע. בשפת סי {cc('9 / 4')} הוא פשוט שתיים: החלק השבור נזרק.",
      say="תשע חלקי ארבע הם שתיים ורבע. בשפת סי, תשע חלקי ארבע הוא פשוט שתיים: החלק השבור נזרק.", do=show("i-s-s1")),
    P("שימו לב: זורקים, לא מעגלים. גם שלוש ושלושה רבעים היה הופך לשלוש.", do=show("i-c1")),
    P("ומה עם מספר שלילי? מינוס תשע חלקי ארבע הם מינוס שתיים ורבע.", do=show("i-s-s2")),
    P("שוב זורקים את השבר, ומקבלים מינוס שתיים. לא מינוס שלוש.", do=show("i-c2")),
    P("החילוק תמיד קוטם לכיוון אפס. מי שמעגל כלפי מטה, כמו בפייתון, יקבל כאן מינוס שלוש ויטעה.", hold=0.4),
], stage='<div class="ct-stack">' + ct.steps("i-s", ["int / int  ->  int",
                                                    " 9 / 4  =  2.25   ->   2",
                                                    "-9 / 4  = -2.25   ->  -2"], size=38) + '</div>',
   panel=st.card("i-c1", "rule", "🔑 שלם חלקי שלם: החלק השבור נזרק")
         + st.card("i-c2", "trap", f"⚠️ {cc('-9 / 4')} הוא {cc('-2')}, לא {cc('-3')}: קטימה לכיוון אפס"))

mod = Scene("mod", "שארית", [
    P(f"האופרטור אחוז נותן את השארית. {cc('9 % 4')} הוא אחת, כי תשע הוא פעמיים ארבע ועוד אחת.",
      say="האופרטור אחוז נותן את השארית. תשע אחוז ארבע הוא אחת, כי תשע הוא פעמיים ארבע ועוד אחת.", do=show("m-s-s0")),
    P("ואיך מוצאים שארית של מספר שלילי? יש כלל אחד שתמיד מתקיים.", do=show("m-c0")),
    P("המנה כפול המחלק, ועוד השארית, מחזירים בדיוק את המספר המקורי.", hold=0.2),
    P("מינוס תשע חלקי ארבע הוא מינוס שתיים. מינוס שתיים כפול ארבע הוא מינוס שמונה.", do=show("m-s-s1")),
    P("כמה חסר כדי להגיע ממינוס שמונה למינוס תשע? מינוס אחת. זאת השארית.", do=show("m-s-s2")),
    P("ומה עם תשע אחוז מינוס ארבע? המנה מינוס שתיים, כפול מינוס ארבע זה שמונה, והשארית אחת.", do=show("m-s-s3")),
    P("מכאן הכלל המהיר: לשארית יש תמיד הסימן של המספר שמחלקים, זה שמשמאל.", do=show("m-c1")),
    P("ולמחלק, זה שמימין, אין השפעה על הסימן שלה.", hold=0.4),
], stage='<div class="ct-stack">' + ct.steps("m-s", [" 9 %  4  =  1          9 = 2*4 + 1",
                                                    "-9 /  4  = -2         -2*4 = -8",
                                                    "-9 %  4  = -1         -9 = -8 + (-1)",
                                                    " 9 % -4  =  1          9 = (-2)*(-4) + 1"], size=32) + '</div>',
   panel=st.card("m-c0", "rule", f"🔑 {cc('(a / b) * b + a % b == a')}")
         + st.card("m-c1", "rule", "🔑 סימן השארית = סימן המספר שמשמאל"))

mix = Scene("mix", "שלם מול ממשי", [
    P("ומתי החילוק כן ממשי? רק כשלפחות אחד משני הצדדים שלו הוא ממשי.", do=show("x-wrap")),
    P("שתי השורות כאן נראות כמעט זהות. ההבדל הוא איפה עומד המספר הממשי.", hold=0.2),
    P("בשורה הראשונה מחשבים משמאל לימין. קודם שבע חלקי שתיים: שני שלמים, ולכן שלוש.",
      do=show("x-code-h1", "x-s-s0")),
    P("רק אחר כך כופלים בשתיים נקודה אפס, ומקבלים שש נקודה אפס. החצי כבר אבד.", do=show("x-s-s1", "x-out-o0")),
    P("בשורה השנייה המספר הממשי נמצא בחילוק עצמו. שבע חלקי שתיים נקודה אפס הוא שלוש וחצי.",
      do=hide("x-code-h1") + show("x-code-h2", "x-s-s2")),
    P("כפול שתיים: שבע נקודה אפס.", do=show("x-s-s3", "x-out-o1")),
    P("הכלל: כל חילוק נבדק לבד, ברגע שהוא מחושב. מה שבא אחריו כבר לא מחזיר את מה שנזרק.",
      do=hide("x-code-h2") + show("x-c1"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="x-wrap" class="h">{wc.code("x-code", EX2, size=34)}</div>'
         + ct.steps("x-s", ["7 / 2     =  3        (int)",
                            "3 * 2.0   =  6.0",
                            "7 / 2.0   =  3.5      (double)",
                            "3.5 * 2   =  7.0"], size=30)
         + ct.console("x-out", ["6.0", " 7.0"]) + '</div>',
   panel=st.card("x-c1", "rule", "🔑 כל חילוק נבדק לבד: שלם חלקי שלם נותן שלם, גם באמצע ביטוי ממשי"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן: מה מדפיסה התוכנית?", do=show("e-wrap")),
    P("המשתנה אַיי מתחיל במינוס חמש וגדל בשלוש בכל סיבוב: מינוס חמש, מינוס שתיים, אחת וארבע.", do=show("e-code-h2")),
    P("בכל סיבוב מוסיפים לסכום את המנה ואת השארית בחלוקה בשלוש.", do=hide("e-code-h2") + show("e-code-h3")),
    P("מינוס חמש חלקי שלוש: מינוס אחת, כי קוטמים לכיוון אפס. השארית מינוס שתיים, עם הסימן של מינוס חמש.",
      do=show("e-tab-r0")),
    P("ביחד מינוס שלוש, וזה הסכום עד עכשיו.", do=show("e-var-v0")),
    P("מינוס שתיים חלקי שלוש הוא אפס, והשארית מינוס שתיים. הסכום יורד למינוס חמש.",
      do=show("e-tab-r1") + hide("e-var-v0") + show("e-var-v1")),
    P("אחת חלקי שלוש: אפס, ושארית אחת. הסכום עולה למינוס ארבע.",
      do=show("e-tab-r2") + hide("e-var-v1") + show("e-var-v2")),
    P("ארבע חלקי שלוש: אחת, ושארית אחת. מוסיפים שתיים, והסכום מינוס שתיים.",
      do=show("e-tab-r3") + hide("e-var-v2") + show("e-var-v3")),
    P("עכשיו אַיי שווה שבע, והלולאה נגמרת. מודפס מינוס שתיים.", do=hide("e-code-h3") + show("e-code-h4", "e-out-o0"), hold=0.3),
    P("והמלכודת: מי שמעגל כלפי מטה מקבל מינוס שתיים חלקי שלוש ששווה מינוס אחת, ושארית חיובית.", do=show("e-t")),
    P("בדרך הזאת יוצא בסוף שתיים, ולא מינוס שתיים. סימן הפוך, ותשובה שגויה.", hold=0.2),
    P("בנימוק כתבו את שני הכללים: קטימה לכיוון אפס, ושארית עם הסימן של המספר שמחלקים.", do=show("e-ok"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="e-wrap" class="h">{wc.code("e-code", EXQ, size=30)}</div>'
         + ct.table("e-tab", ["<code>i</code>", "<code>i / 3</code>", "<code>i % 3</code>", "סכום"],
                    [[str(i), str(cdiv(i, 3)), str(cmod(i, 3)), str(s)] for i, s in zip(I, SUMS)],
                    ltr_cols=(0, 1, 2, 3), size=30)
         + ct.console("e-out", ["-2"]) + '</div>',
   panel='<div class="qstem"><span class="qid">בסגנון מבחן</span>מה מדפיסה התוכנית? נמקו.</div>'
         + ct.var("e-var", "s", [str(v) for v in SUMS])
         + st.card("e-t", "trap", f"⚠️ עיגול כלפי מטה: {cc('-2 / 3')} כאילו {cc('-1')}, והתשובה יוצאת 2")
         + st.card("e-ok", "rule", "🔑 קטימה לכיוון אפס, ושארית עם סימן המספר שמשמאל"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: שלם חלקי שלם נותן שלם. החלק השבור נזרק, תמיד לכיוון אפס.", do=show("r-1")),
    P("לשארית יש הסימן של המספר שמחלקים, וזה נובע מהכלל: מנה כפול מחלק ועוד שארית מחזירים את המספר.", do=show("r-2")),
    P("החילוק ממשי רק אם אחד מהצדדים שלו ממשי, וכל חילוק נבדק לבד, משמאל לימין.", do=show("r-3")),
    P("ומה שנזרק בחילוק שלם לא חוזר אחר כך. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="ct-stack">' + ct.steps("r-s", ["-9 / 4  =  -2", "-9 % 4  =  -1", "7 / 2 * 2.0  =  6.0"],
                                            size=38, hidden_all=False) + '</div>',
   panel=st.card("r-1", "rule", "🔑 שלם חלקי שלם: קטימה לכיוון אפס")
         + st.card("r-2", "rule", "🔑 סימן השארית = סימן המספר שמשמאל")
         + st.card("r-3", "rule", "🔑 ממשי רק כשאחד הצדדים ממשי")
         + st.card("r-4", "trap", "⚠️ המרה אחרי החילוק לא מחזירה את מה שנזרק"))

VIDEO = Video("T02", "c_traps", "חילוק שלם ושארית", [title, idea, mod, mix, exam, recap], bank={})
