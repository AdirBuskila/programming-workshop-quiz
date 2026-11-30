# -*- coding: utf-8 -*-
"""L08 · מבחן גמר: שאלות מהמבחן — boss walkthrough (build: tools/video/vid.py L08).

Source: courses/linked_lists/C08.js (boss: exam-size list questions; its checklist: draw the list, pick the pointers,
edge cases, "do not allocate" / "create" / "free"). Walkthrough of two exam questions the boss quiz does not use:
  23B-B-Q1 (Josephus on a circular list, m = 3, the exam's own figure 1..8): the official solution, three rounds
            animated, then the order 3 6 1 5 2 8 4 7 and how the last item turns lst into NULL;
  19B-B-Q2 (insert the strings of an array into a sorted list of strings, skipping those already in it): one
            insertion helper and the outer loop, on new data (the list ant, cat, fox and S = {dog, cat, ace}).
Both are open questions (bank key None). 23B-A-Q1 (the polynomial) is left out to keep the video at length.
Avoided on purpose: the boss items 25B-A-Q1 (removing spaces), 25B-B-Q1 (lists holding all of L), 20B-A-Q2 (cutting a
sorted circle), 20B-B-Q2 (prefix lists), and every C01..C07 quiz case. Content note: the official 19B-B-Q2 solution
tests strcmp(...) == 1, which relies on a library whose strcmp returns exactly 1; the video uses > 0.
Every result is computed here and checked with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_linked_lists as ll
from w_code import cc

# ---------------------------------------------------------------- 23B-B-Q1 (verified)
QJ = BANK["23B-B-Q1"]
assert "correctId" not in QJ and "3 -> 6 -> 1 -> 5 -> 2 -> 8 -> 4 -> 7" in QJ["question"]
JSOL = QJ["solution"].split("```c")[1].split("```")[0]
N, MM = 8, 3
ring_v = list(range(1, N + 1))
order, pos, rounds = [], 0, []
cur = ring_v[:]
while cur:
    lst = (pos + MM - 2) % len(cur)               # lst after the m-2 steps: the item before the m-th
    k = (lst + 1) % len(cur)
    rounds.append((cur[lst], cur[k]))
    order.append(cur.pop(k))
    pos = k % len(cur) if cur else 0
assert order == [3, 6, 1, 5, 2, 8, 4, 7]
assert rounds[:3] == [(2, 3), (5, 6), (8, 1)]
r = wc.c_run(r"""#include <stdio.h>
#include <stdlib.h>
typedef struct node { int value; struct node* next; } node;
""" + JSOL + r"""
int main(void) { node *h = NULL, *t = NULL, *p; int i;
  for (i = 1; i <= 8; i++) { node *x = malloc(sizeof *x); x->value = i; x->next = NULL; if (!h) h = t = x; else { t->next = x; t = x; } }
  t->next = h;
  for (p = JosephusPermutation(h, 3); p; p = p->next) printf("%d ", p->value);
  return 0; }
""")
assert r is None or r.split() == [str(v) for v in order]
JCODE = """while (lst != NULL)
{
    for (i = 0; i < m - 2; i++)
        lst = lst->next;
    tmp = lst->next;
    lst->next = tmp->next;
    tmp->next = NULL;
    if (head == NULL) head = tail = tmp;
    else { tail->next = tmp; tail = tail->next; }
    lst = lst->next;
}"""
JN = " ".join(JSOL.split())
for ln in ("for (i = 0; i < m - 2; i++)", "tmp = lst->next;", "lst->next = tmp->next;", "tmp->next = NULL;",
           "head = tail = tmp;", "tail->next = tmp;", "tail = tail->next;", "lst = lst->next;"):
    assert ln in JN, ln

# ---------------------------------------------------------------- 19B-B-Q2 (verified)
QS = BANK["19B-B-Q2"]
assert "correctId" not in QS and "by reference" in QS["question"] and "עוד לא נמצאות" in QS["question"]
assert "strcmp(str, curr_point->string)==1" in QS["solution"]
INIT, SS = ["ant", "cat", "fox"], ["dog", "cat", "ace"]
lst2 = INIT[:]
for w in SS:
    if w not in lst2:
        lst2.append(w)
        lst2.sort()
FINAL = lst2
assert FINAL == ["ace", "ant", "cat", "dog", "fox"]
SCODE = """void insert_sorted(char *str, Item **plist)
{
    Item *curr = *plist, *prev = NULL, *t;
    while (curr && strcmp(str, curr->string) > 0)
    { prev = curr; curr = curr->next; }
    if (curr && strcmp(str, curr->string) == 0)
        return;
    t = (Item *)malloc(sizeof(Item));
    t->string = (char *)malloc(strlen(str) + 1);
    strcpy(t->string, str);
    t->next = curr;
    if (prev == NULL) *plist = t;
    else prev->next = t;
}"""
r = wc.c_run(r"""#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct item { char *string; struct item *next; } Item;
""" + SCODE + r"""
void insert_all(char **S, int n, Item **plist) { int i; for (i = 0; i < n; i++) insert_sorted(S[i], plist); }
int main(void) { Item *L = NULL, *p; char *init[] = {"fox", "cat", "ant"}, *S[] = {"dog", "cat", "ace"};
  insert_all(init, 3, &L); for (p = L; p; p = p->next) printf("%s ", p->string); printf("| ");
  insert_all(S, 3, &L); for (p = L; p; p = p->next) printf("%s ", p->string); return 0; }
""")
assert r is None or r == "ant cat fox | ace ant cat dog fox"

LST, TMP, NUL, NX, PV, CU = "לִיסְט", "טֶמְפּ", "נָאל", "נֶקְסְט", "פְּרֶב", "קֶרְר"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה שלב הגמר של הקורס: שתי שאלות רשימות מקושרות מהמבחנים, בגודל מלא."),
    P("לפני כל שאלה: מציירים את הרשימה, בוחרים מצביעים, ובודקים מקרי קצה.", hold=0.4),
], stage='<div class="kicker">L08 · רשימות מקושרות</div><h1>מבחן גמר: שאלות מהמבחן</h1>'
         '<p>יוספוס על רשימה מעגלית, והכנסה לרשימה ממוינת של מחרוזות.</p>', layout="title")

jos = Scene("jos", "יוספוס", [
    P("שאלה ראשונה: רשימה מעגלית, ומספר אֶם. מנתקים כל איבר שלישי, ומעבירים אותו לרשימה חדשה רגילה.",
      do=show("j-q", "j1-l0")),
    P("הספירה מתחילה באיבר שהמצביע מקבל. והפונקציה לא מקצה איברים: היא מעבירה את הקיימים.", do=show("j-c0")),
    P("כדי לנתק איבר צריך את האיבר שלפניו. לכן מתקדמים רק אֶם פחות שתיים צעדים, ולא אֶם פחות אחת.",
      do=show("j-wrap", "j-code-h3", "j-code-h4")),
    P("כאן צעד אחד: המצביע עובר מאחת לשתיים, ושלוש הוא האיבר שיוצא.", do=hide("j1-l0") + show("j1-l1", "j1-t2")),
    P(f"{cc('tmp')} מקבל את שלוש, ושתיים מדלג עליו ומצביע ישר על ארבע.",
      say=f"{TMP} מקבל את שלוש, ושתיים מדלג עליו ומצביע ישר על ארבע.",
      do=hide("j-code-h3", "j-code-h4") + show("j-code-h5", "j-code-h6", "j1-x2")),
    P(f"שלוש מקבל {cc('NULL')}, ומתחבר לסוף הרשימה החדשה עם זנב, כמו שלמדנו.",
      say=f"שלוש מקבל {NUL}, ומתחבר לסוף הרשימה החדשה עם זנב, כמו שלמדנו.",
      do=hide("j-code-h5", "j-code-h6") + show("j-code-h7", "j-code-h8", "j-code-h9", "j-o-o0")),
    P("החיבור לרשימה החדשה: באיבר הראשון הראש והזנב מקבלים אותו, ואחר כך כל איבר נכנס אחרי הזנב.", hold=0.2),
    P("ואז המצביע מתקדם לארבע. משם מתחילה הספירה הבאה.",
      do=hide("j-code-h7", "j-code-h8", "j-code-h9", "j1-l1", "j1-t2") + show("j-code-h10", "j1-l3")),
    P("סיבוב שני: ספירה ארבע, חמש, שש. שש יוצא, וממשיכים משבע.",
      do=hide("j-code-h10", "j1-l3") + show("j1-l4", "j1-t5", "j1-x5", "j-o-o1")),
    P("סיבוב שלישי: שבע, שמונה, ואחת. אחת יוצא.", do=hide("j1-l4", "j1-t5") + show("j1-l7", "j1-t0", "j1-x0", "j-o-o2")),
    P("וככה עד הסוף: חמש, שתיים, שמונה, ארבע, ושבע אחרון.",
      do=hide("j1-l7", "j1-t0") + show("j1-x4", "j1-x1", "j1-x7", "j1-x3", "j-o-o3", "j-o-o4", "j-o-o5", "j-o-o6", "j-o-o7")),
    P("בדיוק הסדר שבשאלה. ואיך הלולאה נגמרת? נסתכל על האיבר האחרון.", do=show("j-code-h1"), hold=0.3),
    P(f"נשאר רק שבע, וה-{cc('next')} שלו מצביע על עצמו. אז {cc('tmp')} הוא אותו איבר כמו {cc('lst')}.",
      say=f"נשאר רק שבע, וה{NX} שלו מצביע על עצמו. אז {TMP} הוא אותו איבר כמו {LST}.", do=hide("j-code-h1") + show("j-c1")),
    P(f"השורה {cc('tmp->next = NULL')} מאפסת גם את {cc('lst->next')}, ולכן הצעד האחרון מביא אותו לנאל.",
      say=f"השורה {TMP} חץ {NX} שווה {NUL} מאפסת גם את {LST} חץ {NX}, ולכן הצעד האחרון מביא אותו ל{NUL}.",
      do=show("j-code-h7", "j-code-h10")),
    P("והמלכודת: לספור אֶם פחות אחת צעדים. אז המצביע עומד על האיבר שצריך לצאת, ואין דרך לנתק אותו.",
      do=hide("j-code-h7", "j-code-h10") + show("j-t"), hold=0.4),
], stage='<div class="ll-row">' + ll.ring("j1", ring_v, markers=[("l", "lst")], inner=[("t", "tmp")], R=210, maxw=400)
         + '<div class="ll-stack">' + f'<div id="j-wrap" class="h">{wc.code("j-code", JCODE, size=19)}</div>'
         + ll.console("j-o", [str(v) for v in order], label="חדשה") + '</div></div>',
   panel=f'<div class="qstem" id="j-q" style="font-size:28px"><span class="qid">{QJ["id"]}</span>מעבירים כל איבר '
         f'שלישי ({cc("m = 3")}) מהמעגל לרשימה חדשה, בסדר ההוצאה.</div>'
         + st.card("j-c0", "rule", "🔑 בלי הקצאות: מעבירים איברים קיימים")
         + st.card("j-c1", "ex", f"איבר אחרון: {cc('lst == tmp')}")
         + st.card("j-t", "trap", f"⚠️ {cc('m - 2')} צעדים: עוצרים על האיבר <b>שלפני</b>"))

srt = Scene("sorted", "רשימה ממוינת", [
    P("שאלה שנייה: רשימה של מחרוזות, ממוינת בסדר מילוני. מכניסים אליה את כל המחרוזות של מערך.", do=show("s-q")),
    P("רק מחרוזות שעוד לא ברשימה, ובמקום הנכון, כך שהרשימה תישאר ממוינת.", do=show("s-in")),
    P("והראש יכול להשתנות, ולכן הרשימה מועברת בכתובת: מצביע למצביע.", do=show("s-c0")),
    P("נפרק לפונקציית עזר שמכניסה מחרוזת אחת. הפונקציה הראשית רק עוברת על המערך וקוראת לה.",
      do=show("s-wrap")),
    P(f"מתקדמים כל עוד המחרוזת החדשה גדולה מהנוכחית, עם {cc('prev')} ו-{cc('curr')}, כמו במחיקה.",
      say=f"מתקדמים כל עוד המחרוזת החדשה גדולה מהנוכחית, עם {PV} ו{CU}, כמו במחיקה.", do=show("s-code-h4", "s-code-h5")),
    P("דוג: גדולה מאַנְט ומקֶט, ועוצרים על פוֹקְס. מקצים איבר וגם מחרוזת, ומחברים אותו בין קֶט לפוֹקְס.",
      do=hide("s-code-h4", "s-code-h5") + show("sl-pv2", "sl-cu4", "sl-n3", "sl-a3", "s-code-h12") + hide("sl-s2-4")
         + show("sl-a2")),
    P("קֶט: עוצרים עליה, והיא שווה. היא כבר ברשימה, ולכן יוצאים בלי להכניס.",
      do=hide("sl-pv2", "sl-cu4", "s-code-h12") + show("sl-cu2", "sl-hn2", "s-code-h6", "s-code-h7")),
    P(f"אֵייס: קטנה מאַנְט, והלולאה לא זזה. {cc('prev')} נשאר {cc('NULL')}, ולכן היא הופכת לראש.",
      say=f"אֵייס: קטנה מאַנְט, והלולאה לא זזה. {PV} נשאר {NUL}, ולכן היא הופכת לראש.",
      do=hide("sl-cu2", "sl-hn2", "s-code-h6", "s-code-h7", "sl-ha1") + show("sl-cu1", "sl-n0", "sl-a0", "sl-ha", "s-code-h11")),
    P("התוצאה ממוינת, וכל מחרוזת מופיעה פעם אחת.", do=hide("sl-cu1", "s-code-h11") + show("s-c1"), hold=0.3),
    P("והפונקציה הראשית היא לולאה אחת על המערך, שקוראת לפונקציית העזר עם כל מחרוזת, ומעבירה הלאה את אותו מצביע למצביע.",
      hold=0.2),
    P("שימו לב גם שמקצים פעמיים: איבר, ומחרוזת חדשה בגודל האורך ועוד אחד, בשביל תו הסיום.", do=show("s-code-h9")),
    P(f"ומלכודת: בפתרון הרשמי בודקים {cc('strcmp(...) == 1')}. התקן מבטיח רק ערך חיובי, לא דווקא אחת.",
      say="ומלכודת: בפתרון הרשמי בודקים שהשוואת המחרוזות מחזירה בדיוק אחת. התקן מבטיח רק ערך חיובי, לא דווקא אחת.",
      do=hide("s-code-h9") + show("s-t")),
    P("לכן כותבים גדול מאפס. ובמבחן, תמיד בודקים גם את המקרה שבו הראש משתנה.", hold=0.4),
], stage='<div class="ll-stack">' + ll.links("sl", FINAL, markers=[("pv", "prev"), ("cu", "curr")], heads=[1],
                                             skips=[(2, 4)], start_hidden=("n0", "a0", "n3", "a2", "a3", "ha"),
                                             start_shown=("ha1", "s2-4"))
         + f'<div id="s-wrap" class="h">{wc.code("s-code", SCODE, size=19)}</div></div>',
   panel=f'<div class="qstem" id="s-q" style="font-size:28px"><span class="qid">{QS["id"]}</span>מכניסים לרשימה '
         'הממוינת את מחרוזות המערך שעוד לא נמצאות בה.</div>'
         + st.card("s-in", "plain", f'{cc("S = {\"dog\", \"cat\", \"ace\"}")}')
         + st.card("s-c0", "rule", f"🔑 הראש משתנה: {cc('Item **plist')}")
         + st.card("s-c1", "ex", "ace → ant → cat → dog → fox")
         + st.card("s-t", "trap", f"⚠️ {cc('strcmp')} מחזירה ערך חיובי כלשהו: בודקים {cc('> 0')}"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: ברשימה מעגלית, כדי לנתק איבר עוצרים על האיבר שלפניו.", do=show("r-1")),
    P("מעבירים איברים בלי הקצאה: מנתקים, מאפסים את הנקסט, ומחברים לסוף עם זנב.",
      say=f"מעבירים איברים בלי הקצאה: מנתקים, מאפסים את ה{NX}, ומחברים לסוף עם זנב.", do=show("r-2")),
    P("בהכנסה ממוינת: מחפשים עם קודם ונוכחי, בודקים כפילות, ומטפלים בראש לחוד.", do=show("r-3")),
    P("וכל שאלה גדולה מתחילה בציור קטן ובפונקציית עזר. בהצלחה במבחן!", do=show("r-4"), hold=0.6),
], stage='<div class="ll-stack">' + ll.links("rc", FINAL, maxw=1000) + '</div>',
   panel=st.card("r-1", "rule", f"🔑 עוצרים על האיבר שלפני: {cc('m - 2')} צעדים")
         + st.card("r-2", "rule", f"🔑 {cc('tmp->next = NULL')} ואז זנב")
         + st.card("r-3", "rule", f"🔑 {cc('prev')} / {cc('curr')}, כפילות, ראש")
         + st.card("r-4", "plain", "ציור, מצביעים, מקרי קצה"))

VIDEO = Video("L08", "linked_lists", "מבחן גמר: שאלות מהמבחן", [title, jos, srt, recap],
              bank={"23B-B-Q1": None, "19B-B-Q2": None})
