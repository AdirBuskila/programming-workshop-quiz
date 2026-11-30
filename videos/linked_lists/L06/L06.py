# -*- coding: utf-8 -*-
"""L06 · רשימות מעגליות — video script (build: tools/video/vid.py L06).

Source: courses/linked_lists/C06.js (lesson + goal: walk a circular list without an endless loop, and find the maximum
of a sorted circular list). Exam anchor: 21B-A-Q2 (two circular lists sharing one value are joined into one circle),
an open question (bank key None) that no guided quiz uses, solved on the exam's own figure: L1 = 3, 5, 9, 4, 7 (entry 3),
L2 = 6, 5, 8, 2 (entry 6). The video shows the nested do-while search for the items before the common ones, and the
four-line splice of the official solution; the one-item special case is named as a trap.
Avoided on purpose: every C06 quiz case (the 2 -> 4 -> 7 -> 9 circle: while (p->next && n < 100), the do-while sum from
7; the one-item sorted circle; 3 -> 5 -> 8 -> 12 from 5; the p->next != start count bug). The do-while walk is shown as
printing 6 -> 3 -> 8 -> 1 from 8, and the sorted-maximum loop on 10 -> 20 -> 30 -> 40 -> 50 from 30 without counting
its steps; the boss item 20B-A-Q2 (cutting the sorted circle) is not solved. Every value is computed here and checked
with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_linked_lists as ll
from w_code import cc

# ---------------------------------------------------------------- data (verified)
PRE = r"""#include <stdio.h>
#include <stdlib.h>
typedef struct item { int data; struct item *next; } Item;
Item *ring(int *v, int n) { Item *h = NULL, *t = NULL; int i; for (i = 0; i < n; i++) { Item *x = malloc(sizeof *x);
  x->data = v[i]; x->next = NULL; if (!h) h = t = x; else { t->next = x; t = x; } } t->next = h; return h; }
"""
R1 = [6, 3, 8, 1]
S0 = 2                                   # start on 8
ORDER = [R1[(S0 + k) % len(R1)] for k in range(len(R1))]
assert ORDER == [8, 1, 6, 3]
DOW = """Item *p = start;
do
{
    printf("%d ", p->data);
    p = p->next;
} while (p != start);"""
r = wc.c_run(PRE + "int main(void){ int v[] = {6, 3, 8, 1}; Item *start = ring(v, 4)->next->next;\n" + DOW
             + "\n int n = 0; p = start; while (p != start) n++; printf(\"| %d\", n); return 0; }")
assert r is None or r == "8 1 6 3 | 0"

SR = [10, 20, 30, 40, 50]
k = 2
while SR[k] < SR[(k + 1) % len(SR)]:
    k = (k + 1) % len(SR)
assert SR[k] == 50 and SR[(k + 1) % len(SR)] == 10
r = wc.c_run(PRE + "int main(void){ int v[] = {10, 20, 30, 40, 50}; Item *p = ring(v, 5)->next->next;\n"
                   "while (p->data < p->next->data) p = p->next; printf(\"%d %d\", p->data, p->next->data); return 0; }")
assert r is None or r == "50 10"

# exam 21B-A-Q2 (the figure: L1 enters at 3, L2 at 6, the common value is 5)
Q = BANK["21B-A-Q2"]
assert "correctId" not in Q and "מעגליות" in Q["question"]
SOL = Q["solution"]
SPLICE = """common = p1->next;
p1->next = p2->next->next;
free(p2->next);
p2->next = common;"""
for line in SPLICE.split("\n"):
    assert line in SOL
L1, L2 = [3, 5, 9, 4, 7], [6, 5, 8, 2]
common = set(L1) & set(L2)
assert common == {5}
i1, i2 = L1.index(5), L2.index(5)
P1, P2 = L1[i1 - 1], L2[i2 - 1]
assert (P1, P2) == (3, 6)
# merged circle from the common item: the rest of L1 after 5, then L2 after its 5, up to 6
MERGED = [5] + L1[i1 + 1:] + L1[:i1] + L2[i2 + 1:] + L2[:i2]
assert MERGED == [5, 9, 4, 7, 3, 8, 2, 6]
fn = SOL.split("```c")[1].split("```")[0]
r = wc.c_run(PRE + fn + "\nint main(void){ int a[] = {3, 5, 9, 4, 7}, b[] = {6, 5, 8, 2};\n"
                        "Item *c = cyclic_lists_combining(ring(a, 5), ring(b, 4)), *p = c;\n"
                        "do { printf(\"%d \", p->data); p = p->next; } while (p != c); return 0; }")
assert r is None or r.split() == [str(v) for v in MERGED]
SEARCH = """Item *p1 = L1, *p2;
do {
    p2 = L2;
    do {
        if (p1->next->data == p2->next->data)
            return;
        p2 = p2->next;
    } while (p2 != L2);
    p1 = p1->next;
} while (p1 != L1);"""

PP, NUL, NX, ST = "פִּי", "נָאל", "נֶקְסְט", "סְטַארְט"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("ברשימה מעגלית האיבר האחרון מצביע בחזרה על הראשון. אין בה נאל בכלל.", say=f"ברשימה מעגלית האיבר האחרון מצביע בחזרה על הראשון. אין בה {NUL} בכלל."),
    P("בסרטון הזה נעבור עליה בלי להיתקע בלולאה אינסופית, ונאחד שתי רשימות מעגליות משאלת מבחן.", hold=0.4),
], stage='<div class="kicker">L06 · רשימות מקושרות</div><h1>רשימות מעגליות</h1>'
         '<p>לעבור על רשימה מעגלית בלי לולאה אינסופית, ולמצוא את המקסימום ברשימה מעגלית ממוינת.</p>', layout="title")

walk = Scene("walk", "מעבר על מעגל", [
    P("הנה רשימה מעגלית: שש, שלוש, שמונה, אחת, ואחרי אחת חוזרים לשש."),
    P(f"לולאה שמחכה ל-{cc('NULL')} לא תיגמר כאן אף פעם, כי כל {cc('next')} מצביע על איבר אמיתי.",
      say=f"לולאה שמחכה ל{NUL} לא תיגמר כאן אף פעם, כי כל {NX} מצביע על איבר אמיתי.", do=show("w-c1")),
    P("ורשימה מעגלית מועברת כמצביע לאיבר כלשהו. אין לה התחלה קבועה.", do=show("w1-st2")),
    P(f"לכן עוצרים כשחוזרים לנקודת ההתחלה. נקרא לה {cc('start')}.", say=f"לכן עוצרים כשחוזרים לנקודת ההתחלה. נקרא לה {ST}.",
      do=show("w-wrap")),
    P(f"אבל בהתחלה {cc('p')} כבר שווה ל-{cc('start')}. לולאת ווייל רגילה הייתה נעצרת לפני הצעד הראשון.",
      say=f"אבל בהתחלה {PP} כבר שווה ל{ST}. לולאת ווייל רגילה הייתה נעצרת לפני הצעד הראשון.", do=show("w1-p2", "w-c2")),
    P("לכן משתמשים בדו ווייל: הגוף רץ קודם, והתנאי נבדק רק אחריו.", do=show("w-code-h2", "w-code-h6")),
    P("מדפיסים שמונה, ומתקדמים לאחת. אחת שונה מההתחלה, ממשיכים.",
      do=hide("w-code-h2", "w-code-h6", "w1-p2") + show("w-code-h4", "w-o-o0", "w1-p3")),
    P("מדפיסים אחת, ואחריה שש ושלוש.", do=hide("w1-p3") + show("w-o-o1", "w-o-o2", "w-o-o3", "w1-p1")),
    P("מאחרי שלוש חוזרים לשמונה. המצביע שווה להתחלה, והלולאה נעצרת. כל איבר הודפס פעם אחת.",
      do=hide("w1-p1", "w-code-h4") + show("w1-p2", "w-code-h6"), hold=0.4),
], stage='<div class="ll-row">' + ll.ring("w1", R1, markers=[("p", "p")], inner=[("st", "start")], maxw=470)
         + f'<div class="ll-stack"><div id="w-wrap" class="h">{wc.code("w-code", DOW, size=28)}</div>'
         + ll.console("w-o", [str(v) for v in ORDER]) + '</div></div>',
   panel=st.card("w-c1", "trap", f"⚠️ אין {cc('NULL')}: {cc('while (p)')} לא נגמרת")
         + st.card("w-c2", "rule", f"🔑 {cc('do { ... } while (p != start);')}"))

sortd = Scene("sorted", "מעגל ממוין", [
    P("ומה אם הרשימה המעגלית ממוינת? הערכים עולים, ורק המקסימום מצביע בחזרה על המינימום.", do=show("s-wrap")),
    P(f"אז המקסימום הוא האיבר היחיד שהנתון שלו לא קטן מהנתון של ה-{cc('next')} שלו.",
      say=f"אז המקסימום הוא האיבר היחיד שהנתון שלו לא קטן מהנתון של ה{NX} שלו.", do=show("s-c1")),
    P("מתחילים משלושים. שלושים קטן מארבעים, ולכן מתקדמים.", do=show("s1-p2")),
    P("ארבעים קטן מחמישים, מתקדמים שוב.", do=hide("s1-p2") + show("s1-p3")),
    P("חמישים קטן מעשר? לא. האיבר שאחרי המקסימום הוא המינימום.", do=hide("s1-p3") + show("s1-p4")),
    P("והלולאה לא יכולה לרוץ לנצח: הערכים עולים ממש, ולכן חייבים להגיע לנקודה שבה הבא קטן יותר.", hold=0.2),
    P("לכן הלולאה נעצרת על המקסימום, ומכל נקודת התחלה מגיעים אליו.",
      do=show("s1-hn4"), hold=0.4),
], stage='<div class="ll-row">' + ll.ring("s1", SR, markers=[("p", "p")], maxw=470)
         + f'<div id="s-wrap" class="h">{wc.code("s-code", "while (p->data < p->next->data)" + chr(10) + "    p = p->next;", size=30)}</div></div>',
   panel=st.card("s-c1", "rule", "🔑 המקסימום: היחיד שהבא אחריו קטן ממנו"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: שתי רשימות מעגליות, ומספר אחד בלבד מופיע בשתיהן. כאן זה חמש.", do=show("e-q", "e1-hn1", "e2-hn1")),
    P("צריך לאחד אותן לרשימה מעגלית אחת, שבה חמש מופיע פעם אחת ומפריד בין שתי הרשימות."),
    P("בלי להקצות איברים חדשים: רק משנים שדות נקסט.", say=f"בלי להקצות איברים חדשים: רק משנים שדות {NX}."),
    P("כדי לשנות חצים צריך את האיברים שלפני המשותפים. לכן בודקים תמיד את ה-נקסט, ולא את האיבר עצמו.",
      say=f"כדי לשנות חצים צריך את האיברים שלפני המשותפים. לכן בודקים תמיד את ה{NX}, ולא את האיבר עצמו.",
      do=show("e-wrap")),
    P("גם כאן אין נאל, ולכן כל סריקה היא דו ווייל שעוצרת כשחוזרים לנקודת הכניסה.",
      say=f"גם כאן אין {NUL}, ולכן כל סריקה היא דו ווייל שעוצרת כשחוזרים לנקודת הכניסה."),
    P("החיפוש הוא שתי לולאות דו ווייל מקוננות: לכל איבר ברשימה הראשונה, סורקים את כל השנייה.",
      do=show("e-code-h1", "e-code-h3", "e-code-h8", "e-code-h10")),
    P(f"אחרי שלוש בא חמש, ואחרי שש בא חמש. מצאנו: {cc('p1')} על שלוש, ו-{cc('p2')} על שש.",
      say="אחרי שלוש בא חמש, ואחרי שש בא חמש. מצאנו: פִּי אחת על שלוש, ופִּי שתיים על שש.",
      do=hide("e-code-h1", "e-code-h3", "e-code-h8", "e-code-h10") + show("e-code-h5", "e1-p0", "e2-q0")),
    P("עכשיו ארבע שורות. שומרים את החמש של הרשימה הראשונה: זה יהיה המשותף.",
      do=hide("e-wrap", "e-code-h5") + show("e-spw", "e-sp-h1")),
    P("שלוש מדלג על החמש ומצביע ישר על שמונה, האיבר שאחרי החמש של הרשימה השנייה.",
      do=hide("e-sp-h1") + show("e-sp-h2")),
    P("החמש של הרשימה השנייה כבר לא בשימוש, ומשחררים אותו.", do=hide("e-sp-h2") + show("e-sp-h3", "e2-x1")),
    P("ושש מצביע על החמש ששמרנו. המעגל סגור.", do=hide("e-sp-h3") + show("e-sp-h4")),
    P("שימו לב לסדר: קודם לוקחים את הכתובת של שמונה דרך החמש השני, ורק אחר כך משחררים אותו.", hold=0.2),
    P("התוצאה: חמש, תשע, ארבע, שבע, שלוש, שמונה, שתיים, שש, וחזרה לחמש. מחזירים את המשותף.",
      do=hide("e-pair", "e-sp-h4") + show("e-merged"), hold=0.4),
    P("והמלכודת: רשימה בת איבר אחד. ה-נקסט שלו מצביע על עצמו, והוא עצמו המשותף.",
      say=f"והמלכודת: רשימה בת איבר אחד. ה{NX} שלו מצביע על עצמו, והוא עצמו המשותף.", do=show("e-t")),
    P("השאלה מזכירה את המקרה הזה במפורש, ובפתרון הרשמי מטפלים בו לחוד, לפני החיפוש.", hold=0.3),
    P("שם האיבר היחיד משוחרר, ומחפשים את המשותף ברשימה השנייה בלולאה פשוטה. היא כבר מעגל שלם.", hold=0.4),
], stage='<div class="swap" style="--swap-h:560px">'
         + '<div id="e-pair"><div class="ll-row">'
         + ll.ring("e1", L1, markers=[("p", "p1")], maxw=500) + ll.ring("e2", L2, markers=[("q", "p2")], maxw=440)
         + '</div></div>'
         + '<div id="e-merged" class="h">' + ll.ring("em", MERGED, R=230, maxw=560) + '</div></div>',
   panel=f'<div class="qstem" id="e-q" style="font-size:28px"><span class="qid">{Q["id"]}</span>איחוד שתי רשימות '
         'מעגליות עם ערך משותף אחד, בלי הקצאות.</div>'
         + '<div class="swap" style="--swap-h:320px">'
         + f'<div id="e-wrap" class="h">{wc.code("e-code", SEARCH, size=21)}</div>'
         + f'<div id="e-spw" class="h">{wc.code("e-sp", SPLICE, size=24)}</div></div>'
         + st.card("e-t", "trap", f"⚠️ איבר יחיד: {cc('p->next == p')}, מקרה נפרד"))

recap = Scene("recap", "סיכום", [
    P(f"לסיכום: ברשימה מעגלית אין {cc('NULL')}, ולכן עוצרים כשחוזרים לנקודת ההתחלה.",
      say=f"לסיכום: ברשימה מעגלית אין {NUL}, ולכן עוצרים כשחוזרים לנקודת ההתחלה.", do=show("r-1")),
    P("משתמשים בדו ווייל, כדי שהגוף ירוץ לפני הבדיקה הראשונה.", do=show("r-2")),
    P("במעגל ממוין, המקסימום הוא האיבר שהבא אחריו קטן ממנו.", do=show("r-3")),
    P("וכשמשנים חצים, מחפשים את האיבר שלפני, ושומרים כתובות לפני שמשחררים. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="ll-stack">' + wc.code("r-code", DOW, size=34) + '</div>',
   panel=st.card("r-1", "rule", f"🔑 עוצרים ב-{cc('p == start')}, לא ב-{cc('NULL')}")
         + st.card("r-2", "rule", f"🔑 {cc('do { ... } while (p != start);')}")
         + st.card("r-3", "rule", f"🔑 ממוין: {cc('while (p->data < p->next->data)')}")
         + st.card("r-4", "trap", "⚠️ שומרים כתובת לפני free"))

VIDEO = Video("L06", "linked_lists", "רשימות מעגליות", [title, walk, sortd, exam, recap], bank={"21B-A-Q2": None})
