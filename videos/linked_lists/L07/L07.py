# -*- coding: utf-8 -*-
"""L07 · היפוך, השוואה ופונקציות עזר — video script (build: tools/video/vid.py L07).

Source: courses/linked_lists/C07.js (lesson + goal: reverse in place, compare two lists, split a problem into a helper).
Exam anchor: 24B-A-Q1 (numListCmp: compare two numbers kept digit by digit in lists, directly on the lists), an open
question (bank key None) that no guided quiz uses. Solved in full in the shape of the official second version (compare
the lengths with a parallel walk, then the first different digit), on new data: 4,0,7 vs 3,9,9,1 (-1) and
6,2,8,1 vs 6,2,5,9 (1); the official examples are asserted too.
Avoided on purpose: every C07 quiz case (the order of the reverse lines as a question; what head prints after one
reverse step on 1 -> 2 -> 3 -> 4 — the video never says what the old head prints mid-way; the return line of equal();
the contains_all bug; the count over A = {1,2 / 2,1,3 / 3 / 1,2,3}). The reverse loop is the lesson's own code, shown
on 5 -> 6 -> 7. equal() and contains_all are not shown. Boss items 25B-A-Q1, 25B-B-Q1, 20B-A-Q2, 20B-B-Q2 are not
touched. Every result is computed here and checked with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_linked_lists as ll
from w_code import cc

# ---------------------------------------------------------------- data (verified)
V = [5, 6, 7]
REV = """Item *prev = NULL, *curr = head, *next;
while (curr)
{
    next = curr->next;
    curr->next = prev;
    prev = curr;
    curr = next;
}
head = prev;"""
r = wc.c_run(ll.c_list(V, "Item *p; " + REV.replace("\n", "\n        ") + '\n for (p = head; p; p = p->next) printf("%d ", p->data);'))
assert r is None or r == "7 6 5"

Q = BANK["24B-A-Q1"]
assert "correctId" not in Q and "numListCmp" in Q["question"] and "ישירות על הרשימות" in Q["question"]
CMP = """int numListCmp(Item *L1, Item *L2)
{
    Item *p1 = L1, *p2 = L2;
    while (p1 && p2) { p1 = p1->next; p2 = p2->next; }
    if (!p1 && p2) return -1;
    if (p1 && !p2) return 1;
    for (; L1; L1 = L1->next, L2 = L2->next)
        if (L1->digit != L2->digit)
            return L1->digit < L2->digit ? -1 : 1;
    return 0;
}"""


def cmp_py(a, b):
    if len(a) != len(b):
        return -1 if len(a) < len(b) else 1
    for x, y in zip(a, b):
        if x != y:
            return -1 if x < y else 1
    return 0


CASES = [([4, 0, 7], [3, 9, 9, 1], -1), ([6, 2, 8, 1], [6, 2, 5, 9], 1),
         ([9, 9, 9, 9], [1, 0, 0, 0, 0], -1), ([5, 3, 7, 0, 1], [5, 3, 6, 8, 7], 1), ([2, 3, 4, 6, 9], [2, 3, 4, 6, 9], 0)]
HARN = r"""#include <stdio.h>
#include <stdlib.h>
typedef struct item { int digit; struct item *next; } Item;
Item *mk(int *v, int n) { Item *h = NULL; while (n--) { Item *t = malloc(sizeof *t); t->digit = v[n]; t->next = h; h = t; } return h; }
""" + CMP + "\nint main(void){\n"
for k, (a, b, want) in enumerate(CASES):
    assert cmp_py(a, b) == want
    assert (want == 0) == (int("".join(map(str, a))) == int("".join(map(str, b))))
    assert want == (int("".join(map(str, a))) > int("".join(map(str, b)))) - (int("".join(map(str, a))) < int("".join(map(str, b))))
    HARN += (f"  {{ int a[] = {{{', '.join(map(str, a))}}}, b[] = {{{', '.join(map(str, b))}}};"
             f" printf(\"%d \", numListCmp(mk(a, {len(a)}), mk(b, {len(b)}))); }}\n")
HARN += "  return 0;\n}\n"
r = wc.c_run(HARN)
assert r is None or r.split() == [str(c[2]) for c in CASES]
assert 4 > 3 and cmp_py([4, 0, 7], [3, 9, 9, 1]) == -1       # the trap: the first digit says "bigger", the length says smaller
A1, B1, A2, B2 = CASES[0][0], CASES[0][1], CASES[1][0], CASES[1][1]

PV, CU, NX, NUL, HEAD = "פְּרֶב", "קֶרְר", "נֶקְסְט", "נָאל", "הֶד"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נהפוך רשימה במקום, בלי ליצור אף איבר חדש, צעד אחרי צעד."),
    P("ואחר כך נשווה שתי רשימות במעבר מקביל, בשאלת מבחן שלמה.", hold=0.4),
], stage='<div class="kicker">L07 · רשימות מקושרות</div><h1>היפוך, השוואה ופונקציות עזר</h1>'
         '<p>להפוך רשימה במקום, להשוות רשימות, ולפרק בעיה לפונקציית עזר.</p>', layout="title")

rev = Scene("rev", "היפוך במקום", [
    P("המטרה: שכל חץ ברשימה יצביע לכיוון ההפוך, והאיבר האחרון יהפוך לראש.", do=show("v-wrap")),
    P("במקום פירושו בלי שום הקצאה: אותם שלושה איברים, ורק שדות הנקסט שלהם משתנים. מעבר אחד על הרשימה.",
      say=f"במקום פירושו בלי שום הקצאה: אותם שלושה איברים, ורק שדות ה{NX} שלהם משתנים. מעבר אחד על הרשימה."),
    P(f"מחזיקים שלושה מצביעים. {cc('prev')}: החלק שכבר הפכנו. בהתחלה הוא ריק.",
      say=f"מחזיקים שלושה מצביעים. {PV}: החלק שכבר הפכנו. בהתחלה הוא ריק.", do=show("v-code-h1", "v-c0")),
    P(f"{cc('curr')}: האיבר שעליו עובדים עכשיו. ו-{cc('next')}: ההמשך שעוד לא נגענו בו.",
      say=f"{CU}: האיבר שעליו עובדים עכשיו. ו{NX}: ההמשך שעוד לא נגענו בו.", do=show("rv-cu0")),
    P(f"צעד ראשון: שומרים את ההמשך. {cc('next')} מצביע על שש.", say=f"צעד ראשון: שומרים את ההמשך. {NX} מצביע על שש.",
      do=hide("v-code-h1") + show("v-code-h4", "rv-nx1")),
    P(f"שני: הופכים את החץ של חמש. הוא מצביע עכשיו על {cc('prev')}, כלומר על {cc('NULL')}.",
      say=f"שני: הופכים את החץ של חמש. הוא מצביע עכשיו על {PV}, כלומר על {NUL}.",
      do=hide("v-code-h4", "rv-a0") + show("v-code-h5", "rv-z0")),
    P("בלי הצעד הראשון, ברגע הזה היינו מאבדים את הכתובת של שש ושל כל ההמשך.", do=show("v-c1")),
    P(f"שלישי ורביעי: {cc('prev')} מתקדם לחמש, ו-{cc('curr')} מתקדם להמשך ששמרנו.",
      say=f"שלישי ורביעי: {PV} מתקדם לחמש, ו{CU} מתקדם להמשך ששמרנו.",
      do=hide("v-code-h5", "rv-cu0", "rv-nx1", "v-c0") + show("v-code-h6", "v-code-h7", "rv-pv0", "rv-cu1")),
    P("סיבוב שני: שומרים את שבע, החץ של שש עובר לחמש, ושניהם מתקדמים.",
      do=hide("v-code-h6", "v-code-h7", "rv-a1", "rv-pv0", "rv-cu1") + show("rv-b1", "rv-pv1", "rv-cu2")),
    P(f"סיבוב שלישי: {cc('next')} שווה {cc('NULL')}, החץ של שבע עובר לשש, ו-{cc('curr')} מגיע לסוף.",
      say=f"סיבוב שלישי: {NX} שווה {NUL}, החץ של שבע עובר לשש, ו{CU} מגיע לסוף.",
      do=hide("rv-a2", "rv-nl", "rv-pv1", "rv-cu2") + show("rv-b2", "rv-pv2", "rv-cu3")),
    P(f"הלולאה נגמרת, ו-{cc('prev')} מצביע על שבע, הראש החדש. מעדכנים את הראש אליו.",
      say=f"הלולאה נגמרת, ו{PV} מצביע על שבע, הראש החדש. מעדכנים את הראש אליו.",
      do=hide("rv-ha") + show("v-code-h9", "rv-ha2")),
    P("הרשימה עכשיו: שבע, שש, חמש. לא נוצר אף איבר, רק החצים התהפכו.", do=hide("v-code-h9") + show("v-c2"), hold=0.4),
    P(f"והראש הישן? הוא מצביע על חמש, שהוא עכשיו האיבר האחרון. לכן ממשיכים רק מ-{cc('prev')}.",
      say=f"והראש הישן? הוא מצביע על חמש, שהוא עכשיו האיבר האחרון. לכן ממשיכים רק מ{PV}.", do=show("v-c3"), hold=0.4),
], stage='<div class="ll-stack">' + f'<div id="v-wrap" class="h">{wc.code("v-code", REV, size=26)}</div>'
         + ll.links("rv", V, markers=[("pv", "prev"), ("cu", "curr"), ("nx", "next")], back=True, heads=[2], maxw=900)
         + '</div>',
   panel=st.card("v-c0", "plain", f"{cc('prev = NULL')}")
         + st.card("v-c1", "rule", f"🔑 קודם שומרים {cc('next')}, ורק אז הופכים חץ")
         + st.card("v-c2", "ex", "5 → 6 → 7 הפכה ל-7 → 6 → 5")
         + st.card("v-c3", "trap", f"⚠️ הראש החדש הוא {cc('prev')}"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מספר שלם שמור ברשימה, ספרה בכל איבר, והספרה המשמעותית בראש.", do=show("e-q")),
    P("צריך להשוות שני מספרים כאלה ולהחזיר מינוס אחת, אחת או אפס. ואסור להמיר את הרשימות למספרים.", do=show("e-c0")),
    P("נתחיל מדוגמה. ארבע מאות ושבע, מול שלושת אלפים תשע מאות תשעים ואחת.", do=show("x1", "x2")),
    P("הספרה הראשונה, ארבע, גדולה משלוש. אבל המספר הראשון קטן יותר!", do=show("x1-hd0", "x2-hd0")),
    P("כי יש לו פחות ספרות. ובמספרים בלי אפסים מובילים, יותר ספרות פירושו מספר גדול יותר.",
      do=hide("x1-hd0", "x2-hd0") + show("e-t")),
    P("לכן קודם משווים אורכים: שני מצביעים מתקדמים יחד, עד שאחד מהם נגמר.", do=show("e-wrap", "e-code-h4")),
    P("משתמשים במצביעי עזר, כי את הראשים עוד נצטרך אחר כך להשוואת הספרות.", do=show("x1-p0", "x2-q0")),
    P("צעד, ועוד צעד, ועוד צעד. כל פעם שניהם מתקדמים יחד.", do=hide("x1-p0", "x2-q0") + show("x1-p2", "x2-q2")),
    P("אחרי שלושה צעדים הראשון שווה נאל, והשני עוד לא. התשובה: מינוס אחת.",
      say=f"אחרי שלושה צעדים הראשון שווה {NUL}, והשני עוד לא. התשובה: מינוס אחת.",
      do=hide("e-code-h4", "x1-p2", "x2-q2") + show("x1-p3", "x2-q3", "e-code-h5")),
    P("ועכשיו שתי רשימות באותו אורך: שש שתיים שמונה אחת, מול שש שתיים חמש תשע.",
      do=hide("x1", "x2", "x1-p3", "x2-q3", "e-code-h5") + show("y1", "y2")),
    P("האורכים שווים, ולכן ההכרעה היא בספרה הראשונה שונה, משמאל לימין.", do=show("e-code-h7", "e-code-h8")),
    P("שש מול שש, שתיים מול שתיים. שווים, ממשיכים.", do=show("y1-hd1", "y2-hd1")),
    P("שמונה מול חמש: שונות. שמונה גדולה, ולכן מוחזר אחת. הספרות שאחריהן כבר לא משנות.",
      do=hide("y1-hd1", "y2-hd1", "e-code-h7", "e-code-h8") + show("y1-hd2", "y2-hd2", "e-code-h9")),
    P("ואם לא נמצאה אף ספרה שונה, המספרים שווים ומוחזר אפס.", do=hide("e-code-h9") + show("e-code-h10"), hold=0.3),
    P("שימו לב לתנאי אחרי לולאת האורכים: בודקים מי נגמר. זה אותו רעיון כמו בכל השוואה של שתי רשימות.",
      do=hide("e-code-h10") + show("e-code-h5", "e-code-h6"), hold=0.3),
    P("ואם רוצים קוד מסודר יותר, מוציאים את השוואת האורכים לפונקציית עזר, והפונקציה הראשית נשארת קצרה וברורה.",
      do=hide("e-code-h5", "e-code-h6"), hold=0.4),
], stage='<div class="swap" style="--swap-h:560px"><div>'
         + ll.links("x1", A1, head="L1", markers=[("p", "p1")], maxw=760, hidden=True)
         + ll.links("x2", B1, head="L2", markers=[("q", "p2")], maxw=980, hidden=True) + '</div><div>'
         + ll.links("y1", A2, head="L1", maxw=980, hidden=True)
         + ll.links("y2", B2, head="L2", maxw=980, hidden=True) + '</div></div>',
   panel=f'<div class="qstem" id="e-q" style="font-size:28px"><span class="qid">{Q["id"]}</span>משווים שני מספרים '
         'השמורים ברשימות, ספרה בכל איבר. מחזירים 1-, 1 או 0.</div>'
         + st.card("e-c0", "plain", "בלי להמיר את הרשימות למספרים")
         + f'<div id="e-wrap" class="h">{wc.code("e-code", CMP, size=18)}</div>'
         + st.card("e-t", "trap", "⚠️ ספרה ראשונה גדולה ≠ מספר גדול: קודם האורך"))

recap = Scene("recap", "סיכום", [
    P(f"לסיכום: היפוך במקום עם שלושה מצביעים. שומרים {cc('next')}, הופכים חץ, ומקדמים.",
      say=f"לסיכום: היפוך במקום עם שלושה מצביעים. שומרים {NX}, הופכים חץ, ומקדמים.", do=show("s-1")),
    P(f"בסוף הראש החדש הוא {cc('prev')}, והראש הישן הוא עכשיו האיבר האחרון.",
      say=f"בסוף הראש החדש הוא {PV}, והראש הישן הוא עכשיו האיבר האחרון.", do=show("s-2")),
    P("השוואת רשימות היא מעבר מקביל, ובסופו בודקים מי מהן נגמרה.", do=show("s-3")),
    P("ובמספרים ברשימה: קודם האורך, ורק אז הספרה הראשונה השונה. נתראה בשלב הבא.", do=show("s-4"), hold=0.6),
], stage='<div class="ll-stack">' + wc.code("r-code", REV, size=32) + '</div>',
   panel=st.card("s-1", "rule", f"🔑 שומרים {cc('next')}, הופכים חץ, מקדמים {cc('prev')} ו-{cc('curr')}")
         + st.card("s-2", "trap", f"⚠️ הראש החדש: {cc('prev')}")
         + st.card("s-3", "rule", f"🔑 {cc('while (p1 && p2)')}, ואז: מי נגמר?")
         + st.card("s-4", "rule", "🔑 אורך קודם, ספרות אחר כך"))

VIDEO = Video("L07", "linked_lists", "היפוך, השוואה ופונקציות עזר", [title, rev, exam, recap], bank={"24B-A-Q1": None})
