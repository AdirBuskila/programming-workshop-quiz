# -*- coding: utf-8 -*-
"""L03 · מעבר, ספירה וחיפוש — video script (build: tools/video/vid.py L03).

Source: courses/linked_lists/C03.js (lesson + goal: count by a condition, reach the last item, search, a safe stop
test). Exam anchor: 19S-B-Q2 (an array AL of lists becomes a list LA of arrays plus a SIZE array), an open question
(bank key None) that no guided quiz uses. The video solves its core: count each list's length before allocating, NULL
for an empty list, and walk the list again from AL[i] to copy. The outer list LA (a dummy item in the official
solution) is only named.
Avoided on purpose: every C03 quiz case (counting values > 3 in 5 -> 1 -> 4 -> 3 -> 8; while (p->next) on an empty
list as a question; the last() bug with while (p); the find blank; the reversed && condition as a question). The
search loop and the order of the && operands are the lesson's own rule and are taught with new data (2 -> 8 -> 5,
searching 5 and 4). The last-item loop is only named as a rule. Boss items 25B-A-Q1, 25B-B-Q1, 20B-A-Q2, 20B-B-Q2 are
not touched. Every value is computed here and checked with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_linked_lists as ll
from w_code import cc

# ---------------------------------------------------------------- data (verified)
A = [6, 3, 8, 5, 7]
c, C_TRACE = 0, [0]
for v in A:
    if v % 2 != 0:
        c += 1
        C_TRACE.append(c)
assert c == 3 and C_TRACE == [0, 1, 2, 3]
COUNT_BODY = 'Item *p; int c = 0;\n for (p = head; p; p = p->next) if (p->data % 2 != 0) c++;\n printf("%d", c);'
r = wc.c_run(ll.c_list(A, COUNT_BODY))
assert r is None or r == "3"

B = [2, 8, 5]
FIND = ('Item *p = head;\n while (p && p->data != X) p = p->next;\n'
        ' if (p) printf("%d", p->data); else printf("NULL");')
for x, want, steps in ((5, "5", 2), (4, "NULL", 3)):
    k = 0
    while k < len(B) and B[k] != x:
        k += 1
    assert k == steps
    r = wc.c_run(ll.c_list(B, FIND.replace("X", str(x))))
    assert r is None or r == want

# exam 19S-B-Q2: count each list, allocate, copy
Q = BANK["19S-B-Q2"]
assert "correctId" not in Q and "SIZE" in Q["question"] and "AL" in Q["question"]
SOL = Q["solution"].replace(" ", "")
assert "(*SIZE)[i]++;" in SOL and "curr_ptr->ptr=NULL;" in SOL and SOL.count("data_lst=AL[i];") == 2
AL = [[4, 1, 6, 3], [], [9, 2]]
SIZE = [len(l) for l in AL]
assert SIZE == [4, 0, 2]
EXAM_C = r"""#include <stdio.h>
#include <stdlib.h>
typedef struct data_item { int data; struct data_item *next; } DataItem;
DataItem *mk(int *v, int n) { DataItem *h = NULL; while (n--) { DataItem *t = malloc(sizeof *t); t->data = v[n]; t->next = h; h = t; } return h; }
int main(void) {
    int a[] = {4, 1, 6, 3}, b[] = {9, 2}, i, j, cnt, *ptr;
    DataItem *AL[3], *p;
    AL[0] = mk(a, 4); AL[1] = NULL; AL[2] = mk(b, 2);
    for (i = 0; i < 3; i++) {
        cnt = 0;
        for (p = AL[i]; p; p = p->next)
            cnt++;
        ptr = cnt ? (int *)malloc(cnt * sizeof(int)) : NULL;
        for (j = 0, p = AL[i]; p; p = p->next)
            ptr[j++] = p->data;
        printf("%d:", cnt);
        if (ptr == NULL) printf("NULL");
        for (j = 0; j < cnt; j++) printf("%d,", ptr[j]);
        printf(" ");
    }
    return 0;
}
"""
r = wc.c_run(EXAM_C)
assert r is None or r == "4:4,1,6,3, 0:NULL 2:9,2,"

# ---------------------------------------------------------------- stage pieces
COUNT = """int c = 0;
for (p = head; p; p = p->next)
    if (p->data % 2 != 0)
        c++;"""
FINDC = """Item *find(Item *head, int x)
{
    Item *p = head;
    while (p && p->data != x)
        p = p->next;
    return p;
}"""
EX = """cnt = 0;
for (p = AL[i]; p; p = p->next)
    cnt++;
ptr = cnt ? malloc(cnt * sizeof(int)) : NULL;
for (j = 0, p = AL[i]; p; p = p->next)
    ptr[j++] = p->data;"""

PP, NUL, NEXT = "פִּי", "נָאל", "נֶקְסְט"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("כמעט כל שאלה על רשימות מתחילה בלולאת מעבר. בסרטון הזה נספור לפי תנאי, ונחפש ערך."),
    P("נראה למה הסדר בתנאי העצירה קובע אם התוכנית קורסת, ונפתור חלק משאלת מבחן.", hold=0.4),
], stage='<div class="kicker">L03 · רשימות מקושרות</div><h1>מעבר, ספירה וחיפוש</h1>'
         '<p>לספור איברים לפי תנאי, להגיע לאחרון, לחפש ערך, ולכתוב תנאי עצירה בטוח.</p>', layout="title")

count = Scene("count", "ספירה לפי תנאי", [
    P("דוגמה ראשונה: כמה ערכים אי זוגיים יש ברשימה?", do=show("c-wrap")),
    P(f"מונה {cc('c')} מתחיל באפס, ועוברים על כל האיברים בלולאה שכבר מכירים.",
      say=f"מונה סִי מתחיל באפס, ועוברים על כל האיברים בלולאה שכבר מכירים.", do=show("c-code-h1", "c-var-v0")),
    P("לכל איבר בודקים תנאי. שארית החלוקה בשתיים שונה מאפס? זה מספר אי זוגי.",
      do=hide("c-code-h1") + show("c-code-h3")),
    P("שש זוגי. לא סופרים.", do=show("cc-p0")),
    P("שלוש אי זוגי. המונה עולה לאחת.", do=hide("cc-p0", "c-var-v0") + show("cc-p1", "c-var-v1", "c-code-h4")),
    P("שמונה זוגי.", do=hide("cc-p1", "c-code-h4") + show("cc-p2")),
    P("חמש אי זוגי: שתיים. ושבע אי זוגי: שלוש.",
      do=hide("cc-p2", "c-var-v1") + show("cc-p4", "c-var-v3")),
    P(f"המצביע מגיע ל-{cc('NULL')}, והתשובה היא שלוש.", say=f"המצביע מגיע ל{NUL}, והתשובה היא שלוש.",
      do=hide("cc-p4", "c-code-h3") + show("cc-p5", "c-c1"), hold=0.4),
    P(f"שימו לב: בסוף הלולאה {cc('p')} שווה {cc('NULL')}. הוא לא נעצר על האיבר האחרון.",
      say=f"שימו לב: בסוף הלולאה {PP} שווה {NUL}. הוא לא נעצר על האיבר האחרון.", do=show("c-c2")),
    P(f"מי שצריך את האחרון עצמו, עוצר מוקדם יותר עם התנאי {cc('p->next')}. אבל זה דורש רשימה לא ריקה.",
      say=f"מי שצריך את האחרון עצמו, עוצר מוקדם יותר עם התנאי {PP} חץ {NEXT}. אבל זה דורש רשימה לא ריקה.",
      do=show("c-c3"), hold=0.4),
], stage='<div class="ll-stack">' + f'<div id="c-wrap" class="h">{wc.code("c-code", COUNT, size=32)}</div>'
         + ll.links("cc", A, markers=[("p", "p")]) + '</div>',
   panel=ll.var("c-var", "c", [str(v) for v in C_TRACE])
         + st.card("c-c1", "ex", "ברשימה 3 ערכים אי זוגיים: 3, 5, 7")
         + st.card("c-c2", "rule", f"🔑 בסוף לולאת המעבר: {cc('p == NULL')}")
         + st.card("c-c3", "rule", f"🔑 עד האחרון: {cc('while (p->next)')}, רק כש-{cc('p != NULL')}"))

find = Scene("find", "חיפוש", [
    P("דוגמה שנייה: חיפוש. רוצים להחזיר את האיבר הראשון שמכיל ערך מסוים, או נאל אם אין כזה.",
      say=f"דוגמה שנייה: חיפוש. רוצים להחזיר את האיבר הראשון שמכיל ערך מסוים, או {NUL} אם אין כזה.", do=show("f-wrap")),
    P("מתקדמים כל עוד יש איבר, וגם הוא לא הערך שמחפשים.", do=show("f-code-h4")),
    P("נחפש חמש. שתיים שונה מחמש, מתקדמים.", do=show("fc-p0")),
    P("שמונה שונה מחמש, מתקדמים.", do=hide("fc-p0") + show("fc-p1")),
    P("חמש שווה לחמש. התנאי שקר, הלולאה נעצרת, ומוחזר האיבר הזה.",
      do=hide("fc-p1", "f-code-h4") + show("fc-p2", "fc-hn2", "f-code-h6"), hold=0.3),
    P("עכשיו נחפש ארבע, שלא נמצא ברשימה. המצביע עובר על כל האיברים.",
      do=hide("fc-p2", "fc-hn2", "f-code-h6") + show("fc-p0", "f-code-h4")),
    P(f"אחרי האחרון הוא שווה {cc('NULL')}. החלק השמאלי של התנאי כבר שקר.",
      say=f"אחרי האחרון הוא שווה {NUL}. החלק השמאלי של התנאי כבר שקר.", do=hide("fc-p0") + show("fc-p3")),
    P("ופה הכלל החשוב: האופרטור וגם מחשב משמאל לימין, ועוצר ברגע שהתוצאה ידועה.", do=show("f-c1")),
    P(f"שמאל שקר, אז כל התנאי שקר, ו-{cc('p->data')} לא נקרא בכלל. מוחזר {cc('NULL')}.",
      say=f"שמאל שקר, אז כל התנאי שקר, ו{PP} חץ דֵּיטָה לא נקרא בכלל. מוחזר {NUL}.", hold=0.4),
    P("אם מחליפים את הסדר, קודם נקרא הנתון של המצביע, ורק אחר כך בודקים אם הוא ריק.", do=show("f-c2")),
    P("כשהערך חסר, זו גישה דרך מצביע ריק: התנהגות לא מוגדרת, ובדרך כלל קריסה.", hold=0.4),
], stage='<div class="ll-stack">' + f'<div id="f-wrap" class="h">{wc.code("f-code", FINDC, size=32)}</div>'
         + ll.links("fc", B, markers=[("p", "p")]) + '</div>',
   panel=st.card("f-c1", "rule", f"🔑 {cc('p && p->data != x')}: קודם {cc('p')}, אחר כך {cc('p->data')}")
         + st.card("f-c2", "trap", f"⚠️ {cc('p->data')} לפני הבדיקה של {cc('p')}: גישה ל-{cc('NULL')} כשהערך חסר"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מקבלים מערך של רשימות מקושרות, ובונים ממנו רשימה של מערכים.", do=show("e-q")),
    P("לכל רשימה במערך נוצר מערך דינמי חדש, עם אותם ערכים באותו סדר.", do=show("e-l0", "e-l1", "e-l2")),
    P(f"ובנוסף צריך מערך {cc('SIZE')} עם הגודל של כל אחד מהמערכים.", say="ובנוסף צריך מערך סַייז עם הגודל של כל אחד מהמערכים.",
      do=show("e-sz")),
    P("הבעיה: כדי להקצות מערך צריך לדעת את הגודל שלו, ורשימה לא שומרת את האורך.", hold=0.2),
    P("לכן הצעד הראשון לכל רשימה הוא מעבר ספירה.", do=show("e-wrap", "e-code-h1", "e-code-h2", "e-code-h3")),
    P("ברשימה הראשונה ארבעה איברים.", do=show("l0-p4", "e-sz-v0")),
    P("הרשימה השנייה ריקה. הלולאה לא נכנסת אפילו פעם אחת, והגודל אפס.", do=hide("l0-p4") + show("l1-hh", "e-sz-v1")),
    P("והשלישית: שני איברים.", do=hide("l1-hh") + show("l2-p2", "e-sz-v2")),
    P("עכשיו מקצים מערך בגודל שספרנו. ולרשימה ריקה לא מקצים כלום: המצביע מקבל נאל, כמו שהשאלה דורשת.",
      say=f"עכשיו מקצים מערך בגודל שספרנו. ולרשימה ריקה לא מקצים כלום: המצביע מקבל {NUL}, כמו שהשאלה דורשת.",
      do=hide("l2-p2", "e-code-h1", "e-code-h2", "e-code-h3") + show("e-code-h4")),
    P("ואז מעתיקים את הערכים, איבר אחרי איבר, לתאים של המערך.", do=hide("e-code-h4") + show("e-code-h5", "e-code-h6")),
    P("והמלכודת: אחרי הספירה המצביע כבר שווה נאל. מי שממשיך איתו להעתקה, לא מעתיק כלום.",
      say=f"והמלכודת: אחרי הספירה המצביע כבר שווה {NUL}. מי שממשיך איתו להעתקה, לא מעתיק כלום.", do=show("e-t")),
    P("לכן ההעתקה מתחילה שוב מהראש של אותה רשימה. גם בפתרון הרשמי עושים בדיוק כך.", hold=0.3),
    P("את הרשימה החיצונית, איבר לכל מערך, בונים בסדר עם הכנסה לסוף, כמו בשלב הקודם.", do=hide("e-code-h5", "e-code-h6"),
      hold=0.4),
], stage='<div class="ll-stack" style="gap:6px">'
         + ll.links("l0", AL[0], head="AL[0]", markers=[("p", "p")], maxw=640, hidden=True).replace('id="l0"', 'id="e-l0"', 1)
         + ll.links("l1", AL[1], head="AL[1]", maxw=640, hidden=True).replace('id="l1"', 'id="e-l1"', 1)
         + ll.links("l2", AL[2], head="AL[2]", markers=[("p", "p")], maxw=640, hidden=True).replace('id="l2"', 'id="e-l2"', 1)
         + '<div id="e-sz" class="h" style="margin-top:14px">' + ll.cells("e-sz", SIZE, "SIZE").replace('id="e-sz"', 'id="e-szc"', 1)
         + '</div></div>',
   panel=f'<div class="qstem" id="e-q"><span class="qid">{Q["id"]}</span>מערך של רשימות ← רשימה של מערכים, '
         f'ומערך {cc("SIZE")} של הגדלים.</div>'
         + f'<div id="e-wrap" class="h">{wc.code("e-code", EX, size=21)}</div>'
         + st.card("e-t", "trap", f"⚠️ אחרי הספירה {cc('p == NULL')}: מעתיקים מ-{cc('AL[i]')} מחדש"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: ספירה לפי תנאי היא לולאת מעבר רגילה, עם בדיקה ומונה.", do=show("s-1")),
    P(f"בסוף לולאה כזו המצביע שווה {cc('NULL')}. כדי לעצור על האחרון בודקים את {cc('p->next')}, ברשימה לא ריקה.",
      say=f"בסוף לולאה כזו המצביע שווה {NUL}. כדי לעצור על האחרון בודקים את {PP} חץ {NEXT}, ברשימה לא ריקה.", do=show("s-2")),
    P("בחיפוש, קודם בודקים שהמצביע לא ריק, ורק אחר כך ניגשים לנתון שלו.", do=show("s-3")),
    P("וכשצריך גודל של רשימה, סופרים במעבר נפרד, ומתחילים שוב מהראש. נתראה בשלב הבא.", do=show("s-4"), hold=0.6),
], stage='<div class="ll-stack">' + wc.code("r-code", FINDC, size=34) + '</div>',
   panel=st.card("s-1", "rule", f"🔑 {cc('if (...) c++;')} בתוך המעבר")
         + st.card("s-2", "rule", f"🔑 {cc('while (p->next)')} עוצר על האחרון")
         + st.card("s-3", "rule", f"🔑 {cc('while (p && p->data != x)')}")
         + st.card("s-4", "trap", "⚠️ אחרי ספירה מתחילים שוב מהראש"))

VIDEO = Video("L03", "linked_lists", "מעבר, ספירה וחיפוש", [title, count, find, exam, recap], bank={"19S-B-Q2": None})
