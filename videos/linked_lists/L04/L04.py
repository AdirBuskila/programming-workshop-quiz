# -*- coding: utf-8 -*-
"""L04 · מחיקת איברים — video script (build: tools/video/vid.py L04).

Source: courses/linked_lists/C04.js (lesson + goal: delete an item, the head included, without losing the rest of the
list and without touching freed memory). Exam part: an original "בסגנון מבחן" question (bank={}): delete every
negative value from a list through Item **head. No fresh bank question fits without being a twin: 23B-B-Q1 (Josephus)
is kept for the boss video L08, and 25B-A-Q1 (removing spaces) is a boss-quiz item.
Avoided on purpose: every C04 quiz case (1 -> 2 -> 3 with prev on 1 and curr on 2; delete_value(&h, 2) on
2 -> 2 -> 5 -> 2 -> 7 and its free count; the prev != NULL bug as a question; deleting 4 from
4 -> 4 -> 1 -> 4 -> 4 -> 2 -> 4; the pointer-to-pointer blank). The unlink rule, the head case and "prev does not move
after a deletion" are the lesson's own rules, taught with new data: 3 -> 9 -> 4 -> 1 (delete 4), 7 -> 2 -> 5 (delete
the head), and the exam list -1 -> 4 -> -3 -> -6 -> 2. Boss items 25B-A-Q1, 25B-B-Q1, 20B-A-Q2, 20B-B-Q2 are not
touched. Every result is computed here and checked with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_code as wc
import w_linked_lists as ll
from w_code import cc

# ---------------------------------------------------------------- data (verified)
PRE = r"""#include <stdio.h>
#include <stdlib.h>
typedef struct item { int data; struct item *next; } Item;
int frees = 0;
Item *mk(int *v, int n) { Item *h = NULL; while (n--) { Item *t = malloc(sizeof *t); t->data = v[n]; t->next = h; h = t; } return h; }
void show(Item *p) { for (; p; p = p->next) printf("%d ", p->data); printf("| "); }
"""
M = [3, 9, 4, 1]
r = wc.c_run(PRE + "int main(void){ int v[] = {3, 9, 4, 1}; Item *h = mk(v, 4), *prev = h->next, *curr = prev->next;\n"
                   "prev->next = curr->next; free(curr); show(h); return 0; }")
assert r is None or r == "3 9 1 |"
assert [x for x in M if x != 4] == [3, 9, 1]

G = [7, 2, 5]
r = wc.c_run(PRE + "void del_head(Item **head){ Item *curr = *head; *head = curr->next; free(curr); }\n"
                   "int main(void){ int v[] = {7, 2, 5}; Item *h = mk(v, 3); del_head(&h); show(h); return 0; }")
assert r is None or r == "2 5 |"

E = [-1, 4, -3, -6, 2]
DELC = """void delete_neg(Item **head)
{
    Item *curr = *head, *prev = NULL, *next;
    while (curr)
    {
        next = curr->next;
        if (curr->data < 0)
        {
            if (prev == NULL) *head = next;
            else prev->next = next;
            free(curr);
        }
        else
            prev = curr;
        curr = next;
    }
}"""
r = wc.c_run(PRE + DELC.replace("free(curr);", "free(curr); frees++;")
             + "\nint main(void){ int v[] = {-1, 4, -3, -6, 2}; Item *h = mk(v, 5); delete_neg(&h); show(h);"
               " printf(\"%d\", frees); return 0; }")
assert r is None or r == "4 2 | 3"
# the pointer trace the animation shows: (curr index, prev index or None, deleted?)
trace, prev = [], None
for i, v in enumerate(E):
    trace.append((i, prev, v < 0))
    if v >= 0:
        prev = i
assert trace == [(0, None, True), (1, None, False), (2, 1, True), (3, 1, True), (4, 1, False)]
assert [v for v in E if v >= 0] == [4, 2] and sum(v < 0 for v in E) == 3
r = wc.c_run(PRE + DELC + "\nint main(void){ int v[] = {-2, -5, -1}; Item *h = mk(v, 3), *e = NULL; delete_neg(&h);"
                          " delete_neg(&e); printf(\"%d %d\", h == NULL, e == NULL); return 0; }")
assert r is None or r == "1 1"
# the trap, simulated (running it would be UB): prev advanced on every step, deletions included
nxt = {i: i + 1 for i in range(len(E))}
nxt[len(E) - 1] = None
freed, prev, head_i = set(), None, 0
for i, v in enumerate(E):
    if v < 0:
        if prev is None:
            head_i = nxt[i]
        else:
            nxt[prev] = nxt[i]          # writes into prev, freed when prev is a deleted item
        freed.add(i)
    prev = i
assert nxt[1] == 3 and 3 in freed     # 4 still points to the freed -6
assert nxt[2] == 4 and 2 in freed     # the -6 deletion wrote into the freed -3

# ---------------------------------------------------------------- stage pieces
UNLINK = """prev->next = curr->next;
free(curr);"""
HEADC = """*head = curr->next;
free(curr);"""

PV, CU, NX, NUL, HEAD = "פְּרֶב", "קֶרְר", "נֶקְסְט", "נָאל", "הֶד"
MK = [("pv", "prev"), ("cu", "curr")]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נמחק איברים מרשימה מקושרת: מהאמצע, מהראש, וגם כמה איברים ברצף."),
    P("המטרה: לא לאבד את המשך הרשימה, ולא לגעת בזיכרון ששוחרר.", hold=0.4),
], stage='<div class="kicker">L04 · רשימות מקושרות</div><h1>מחיקת איברים</h1>'
         '<p>למחוק איבר, כולל הראש, בלי לאבד את ההמשך ובלי לגשת לזיכרון משוחרר.</p>', layout="title")

mid = Scene("mid", "מחיקה מהאמצע", [
    P("ברשימה שלוש, תשע, ארבע, אחת, רוצים למחוק את ארבע."),
    P(f"להוציא איבר מהרשימה פירושו לשנות את ה-{cc('next')} של האיבר שלפניו, כך שידלג עליו.",
      say=f"להוציא איבר מהרשימה פירושו לשנות את ה{NX} של האיבר שלפניו, כך שידלג עליו.", do=show("m-c1")),
    P(f"לכן מחזיקים שני מצביעים: {cc('curr')} על האיבר שמוחקים, ו-{cc('prev')} על האיבר שלפניו.",
      say=f"לכן מחזיקים שני מצביעים: {CU} על האיבר שמוחקים, ו{PV} על האיבר שלפניו."),
    P(f"מחפשים אותו מהראש. {cc('curr')} מתחיל בשלוש, ו-{cc('prev')} ריק, כי לראש אין קודם.",
      say=f"מחפשים אותו מהראש. {CU} מתחיל בשלוש, ו{PV} ריק, כי לראש אין קודם.", do=show("md-cu0")),
    P(f"שלוש הוא לא ארבע. {cc('prev')} עובר לשלוש, ו-{cc('curr')} מתקדם לתשע.",
      say=f"שלוש הוא לא ארבע. {PV} עובר לשלוש, ו{CU} מתקדם לתשע.", do=hide("md-cu0") + show("md-pv0", "md-cu1")),
    P(f"גם תשע לא. שניהם מתקדמים שוב, ו-{cc('curr')} מגיע לארבע. מצאנו, והקודם שלו מוכן.",
      say=f"גם תשע לא. שניהם מתקדמים שוב, ו{CU} מגיע לארבע. מצאנו, והקודם שלו מוכן.",
      do=hide("md-pv0", "md-cu1") + show("md-pv1", "md-cu2")),
    P(f"הצעד הראשון: ה-{cc('next')} של תשע מקבל את ה-{cc('next')} של ארבע, כלומר את הכתובת של אחת.",
      say=f"הצעד הראשון: ה{NX} של תשע מקבל את ה{NX} של ארבע, כלומר את הכתובת של אחת.",
      do=show("m-code-h1") + hide("md-a1") + show("md-s1-3")),
    P("עכשיו מעבר מהראש כבר לא עובר דרך ארבע: שלוש, תשע, אחת.", hold=0.2),
    P(f"והצעד השני: משחררים את האיבר עם {cc('free')}.", say="והצעד השני: משחררים את האיבר עם פְרִי.",
      do=hide("m-code-h1") + show("m-code-h2", "md-x2") + hide("md-a2")),
    P("הסדר חשוב. מי שמשחרר קודם, ואחר כך קורא את ה-נקסט של האיבר המשוחרר, ניגש לזיכרון שכבר לא שלו.",
      say=f"הסדר חשוב. מי שמשחרר קודם, ואחר כך קורא את ה{NX} של האיבר המשוחרר, ניגש לזיכרון שכבר לא שלו.",
      do=hide("m-code-h2") + show("m-c2"), hold=0.4),
    P("ואותן שתי שורות עובדות גם על האיבר האחרון. ה-נקסט שלו הוא נאל, ולכן הקודם פשוט מקבל נאל ונהיה האחרון.",
      say=f"ואותן שתי שורות עובדות גם על האיבר האחרון. ה{NX} שלו הוא {NUL}, ולכן הקודם פשוט מקבל {NUL} ונהיה האחרון.",
      hold=0.3),
], stage='<div class="ll-stack">' + wc.code("m-code", UNLINK, size=34)
         + ll.links("md", M, markers=MK, skips=[(1, 3)]) + '</div>',
   panel=st.card("m-c1", "rule", "🔑 מוחקים איבר דרך האיבר <b>שלפניו</b>")
         + st.card("m-c2", "trap", f"⚠️ לא קוראים שדה של איבר אחרי {cc('free')} שלו"))

headd = Scene("head", "מחיקת הראש", [
    P("ומה אם מוחקים את האיבר הראשון? לראש אין איבר שלפניו.", do=show("g-cu0")),
    P(f"כאן {cc('prev')} שווה {cc('NULL')}, ומה שמשתנה הוא הראש עצמו.",
      say=f"כאן {PV} שווה {NUL}, ומה שמשתנה הוא הראש עצמו.", do=show("g-hh")),
    P("הראש מקבל את האיבר השני, ורק אז משחררים את הראשון.",
      do=hide("g-hh", "g-ha", "g-a0") + show("g-code-h1", "g-ha1", "g-code-h2", "g-x0")),
    P("והראש הוא משתנה של מי שקרא לפונקציה. כמו בהכנסה לראש, הפונקציה מקבלת את הכתובת שלו.",
      do=hide("g-code-h1", "g-code-h2") + show("g-c1")),
    P(f"מי שכותב פונקציית מחיקה עם {cc('Item *head')} משנה רק עותק, והקורא נשאר עם כתובת של איבר משוחרר.",
      say=f"מי שכותב פונקציית מחיקה עם אַייטֶם כוכבית {HEAD} משנה רק עותק, והקורא נשאר עם כתובת של איבר משוחרר.",
      do=show("g-c2"), hold=0.4),
], stage='<div class="ll-stack">' + wc.code("g-code", HEADC, size=34)
         + ll.links("g", G, markers=MK, heads=[1]) + '</div>',
   panel=st.card("g-c1", "rule", f"🔑 מחיקת הראש משנה את {cc('*head')}")
         + st.card("g-c2", "trap", f"⚠️ {cc('Item *head')}: הקורא מחזיק כתובת משוחררת"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: כתבו פונקציה שמוחקת מהרשימה את כל האיברים השליליים, ומשחררת אותם.", do=show("e-q")),
    P("ברשימה שלנו: הראש שלילי, ויש שני שליליים ברצף. בדיוק המקרים שבהם טועים.", do=show("e-wrap")),
    P(f"בכל סיבוב שומרים קודם את {cc('next')}, כי אחרי {cc('free')} כבר אסור לקרוא אותו.",
      say=f"בכל סיבוב שומרים קודם את {NX}, כי אחרי פְרִי כבר אסור לקרוא אותו.", do=show("e-code-h6", "ed-cu0")),
    P(f"מינוס אחת שלילי, ו-{cc('prev')} שווה {cc('NULL')}. זה הראש: הראש עובר לארבע, והאיבר משוחרר.",
      say=f"מינוס אחת שלילי, ו{PV} שווה {NUL}. זה הראש: הראש עובר לארבע, והאיבר משוחרר.",
      do=hide("e-code-h6", "ed-ha", "ed-a0") + show("e-code-h9", "ed-ha1", "ed-x0")),
    P(f"ו-{cc('curr')} מתקדם לאיבר ששמרנו, ארבע.", say=f"ו{CU} מתקדם לאיבר ששמרנו, ארבע.",
      do=hide("e-code-h9", "ed-cu0") + show("e-code-h15", "ed-cu1")),
    P(f"ארבע חיובי, לא מוחקים. עכשיו {cc('prev')} מתקדם אליו.", say=f"ארבע חיובי, לא מוחקים. עכשיו {PV} מתקדם אליו.",
      do=hide("e-code-h15") + show("e-code-h14", "ed-pv1")),
    P(f"מינוס שלוש שלילי. יש לו איבר קודם, אז ה-{cc('next')} של ארבע מדלג עליו, ומשחררים.",
      say=f"מינוס שלוש שלילי. יש לו איבר קודם, אז ה{NX} של ארבע מדלג עליו, ומשחררים.",
      do=hide("e-code-h14", "ed-cu1", "ed-a1", "ed-a2") + show("ed-cu2", "e-code-h10", "ed-s1-3", "ed-x2")),
    P(f"ועכשיו הנקודה החשובה: {cc('prev')} לא זז. הוא נשאר על ארבע, כי ארבע הוא עדיין האיבר האחרון שנשאר.",
      say=f"ועכשיו הנקודה החשובה: {PV} לא זז. הוא נשאר על ארבע, כי ארבע הוא עדיין האיבר האחרון שנשאר.",
      do=hide("e-code-h10") + show("e-c1"), hold=0.3),
    P("מינוס שש גם שלילי. שוב ארבע מדלג, הפעם ישר אל שתיים, ומשחררים.",
      do=hide("ed-cu2", "ed-s1-3", "ed-a3") + show("ed-cu3", "e-code-h10", "ed-s1-4", "ed-x3")),
    P(f"שתיים חיובי, {cc('prev')} מתקדם, ו-{cc('curr')} מגיע ל-{cc('NULL')}.",
      say=f"שתיים חיובי, {PV} מתקדם, ו{CU} מגיע ל{NUL}.",
      do=hide("e-code-h10", "ed-cu3", "ed-pv1") + show("ed-pv4", "ed-cu5")),
    P("נשארה הרשימה ארבע, שתיים, ושוחררו שלושה איברים.", do=show("e-c2"), hold=0.4),
    P(f"המלכודת: מי שמקדם את {cc('prev')} בכל סיבוב, גם אחרי מחיקה, מעביר אותו לאיבר המשוחרר מינוס שלוש.",
      say=f"המלכודת: מי שמקדם את {PV} בכל סיבוב, גם אחרי מחיקה, מעביר אותו לאיבר המשוחרר מינוס שלוש.", do=show("e-t")),
    P("ואז מחיקת מינוס שש משנה איבר שכבר שוחרר, וארבע נשאר מחובר לזיכרון משוחרר.", hold=0.4),
    P("ושני מקרי קצה שכדאי לבדוק בכל שאלת מחיקה. רשימה ריקה: הלולאה לא נכנסת, ושום דבר לא נשבר."),
    P("ורשימה שכל ערכיה שליליים: כל מחיקה היא מחיקת ראש, ובסוף הראש שווה נאל. רשימה ריקה, בדיוק כמו שצריך.",
      say=f"ורשימה שכל ערכיה שליליים: כל מחיקה היא מחיקת ראש, ובסוף הראש שווה {NUL}. רשימה ריקה, בדיוק כמו שצריך.",
      hold=0.4),
], stage='<div class="ll-stack">' + ll.links("ed", E, markers=MK, heads=[1], skips=[(1, 3), (1, 4)])
         + st.card("e-c1", "rule", f"🔑 אחרי מחיקה {cc('prev')} לא זז")
         + st.card("e-c2", "ex", "התוצאה: 4 → 2, ושלוש קריאות free")
         + st.card("e-t", "trap", f"⚠️ {cc('prev = curr')} גם אחרי מחיקה: {cc('prev')} על איבר משוחרר") + '</div>',
   panel='<div class="qstem" id="e-q" style="font-size:28px">מחקו מהרשימה את כל הערכים השליליים ושחררו אותם.</div>'
         + f'<div id="e-wrap" class="h">{wc.code("e-code", DELC, size=20)}</div>')

recap = Scene("recap", "סיכום", [
    P(f"לסיכום: מוחקים דרך האיבר הקודם, {cc('prev->next = curr->next')}, ורק אחר כך משחררים.",
      say=f"לסיכום: מוחקים דרך האיבר הקודם, {PV} חץ {NX} שווה {CU} חץ {NX}, ורק אחר כך משחררים.", do=show("s-1")),
    P(f"לראש אין קודם: משנים את הראש עצמו, ולכן הפונקציה מקבלת {cc('Item **')}.",
      say="לראש אין קודם: משנים את הראש עצמו, ולכן הפונקציה מקבלת אַייטֶם כוכבית כוכבית.", do=show("s-2")),
    P(f"שומרים את {cc('next')} לפני {cc('free')}, ואחרי מחיקה {cc('prev')} נשאר במקום. נתראה בשלב הבא.",
      say=f"שומרים את {NX} לפני פְרִי, ואחרי מחיקה {PV} נשאר במקום. נתראה בשלב הבא.", do=show("s-3"), hold=0.6),
], stage='<div class="ll-stack">' + wc.code("r-code", UNLINK, size=38) + '</div>',
   panel=st.card("s-1", "rule", f"🔑 {cc('prev->next = curr->next; free(curr);')}")
         + st.card("s-2", "rule", f"🔑 ראש: {cc('*head = next;')}")
         + st.card("s-3", "trap", f"⚠️ {cc('next')} לפני {cc('free')}, ו-{cc('prev')} לא זז אחרי מחיקה"))

VIDEO = Video("L04", "linked_lists", "מחיקת איברים", [title, mid, headd, exam, recap], bank={})
