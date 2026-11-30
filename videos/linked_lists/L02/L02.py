# -*- coding: utf-8 -*-
"""L02 · הכנסה לראש ולסוף — video script (build: tools/video/vid.py L02).

Source: courses/linked_lists/C02.js (lesson + goal: create an item, insert at the head / at the tail, why Item**).
Exam anchor: 19S-A-Q2 (build a list of strings from an array S, the i-th item from S[i]: same order), an open question
(bank key None) that no guided quiz uses. The video solves its list-building part with a tail pointer, and only names
the string part (copy the first word up to a space or '\\0'). The official solution uses a malloc'd dummy first item
instead (that technique is C05's): both build the list in the array's order.
Avoided on purpose: every C02 quiz case (insert_head of 1, 2, 3; the 8-item tail scan count; add(h, 9) on 3 -> 5 through
Item *head; the t->next = NULL bug; the (*tail)->next blank in append(Item **head, Item **tail, …)). The Item** rule is
taught with an int analogy and the real call insert_head(&h, …), not with a quiz-like "what is printed" case; tail
insertion is shown with local head/tail variables, not the starred append of the quiz. Worked examples: insert_head
of 6 then 2 into an empty list (comes out 2 -> 6), and building 6 -> 2 -> 9 at the tail. The C03 last-node loop and
its count are not shown. Boss items 25B-A-Q1, 25B-B-Q1, 20B-A-Q2, 20B-B-Q2 are not touched.
Every printed list is computed here and checked with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_linked_lists as ll
from w_code import cc

# ---------------------------------------------------------------- data (verified)
PRE = r"""#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct item { int data; struct item *next; } Item;
Item *new_item(int data, Item *next) { Item *t = (Item *)malloc(sizeof(Item)); t->data = data; t->next = next; return t; }
void insert_head(Item **head, int data) { *head = new_item(data, *head); }
void show(Item *p) { for (; p; p = p->next) printf("%d ", p->data); printf("| "); }
"""

# insert_head of 6, then 2, into an empty list
H_IN = [6, 2]
h = []
for v in H_IN:
    h.insert(0, v)
assert h == [2, 6]
r = wc.c_run(PRE + "int main(void){ Item *h = NULL; insert_head(&h, 6); show(h); insert_head(&h, 2); show(h); return 0; }")
assert r is None or r == "6 | 2 6 |"

# the int analogy: a parameter is a copy
r = wc.c_run(PRE + "void set(int x){ x = 5; } void set2(int *x){ *x = 5; }\n"
                   "int main(void){ int a = 0; set(a); printf(\"%d \", a); set2(&a); printf(\"%d\", a); return 0; }")
assert r is None or r == "0 5"

# tail insertion of 6, 2, 9 with local head / tail
T_IN = [6, 2, 9]
TAIL_BODY = """Item *head = NULL, *tail = NULL, *t; int v[] = {6, 2, 9}, i;
for (i = 0; i < 3; i++) { t = new_item(v[i], NULL);
  if (head == NULL) head = tail = t; else { tail->next = t; tail = t; } }
show(head); printf("%d", tail->data);"""
r = wc.c_run(PRE + "int main(void){ " + TAIL_BODY + " return 0; }")
assert r is None or r == "6 2 9 | 9"

# exam 19S-A-Q2: the list of first words, in the order of S
Q = BANK["19S-A-Q2"]
assert "correctId" not in Q and "S[i]" in Q["question"] and "המילה הראשונה" in Q["question"]
SOL = Q["solution"]
assert "//dummy" in SOL and "curr_ptr->next = (Item *)malloc(sizeof(Item));" in SOL   # official: dummy + tail pointer
S = ["hot tea", "milk", ""]
WORDS = [s.split(" ")[0] for s in S]
assert WORDS == ["hot", "milk", ""]
EXAM_C = r"""#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct item { char *string; struct item *next; } Item;
char *first_word(char *s) { int i = 0; char *w; while (s[i] != '\0' && s[i] != ' ') i++;
  w = (char *)malloc(i + 1); memcpy(w, s, i); w[i] = '\0'; return w; }
Item *new_item(char *s, Item *next) { Item *t = (Item *)malloc(sizeof(Item)); t->string = s; t->next = next; return t; }
Item *build(char **S, int n)
{
    Item *head = NULL, *tail = NULL, *t;
    int i;
    for (i = 0; i < n; i++)
    {
        t = new_item(first_word(S[i]), NULL);
        if (head == NULL) head = tail = t;
        else { tail->next = t; tail = t; }
    }
    return head;
}
Item *build_rev(char **S, int n) { Item *head = NULL; int i; for (i = 0; i < n; i++) head = new_item(first_word(S[i]), head); return head; }
int main(void) {
    char *S[] = {"hot tea", "milk", ""};
    Item *p;
    for (p = build(S, 3); p; p = p->next) printf("[%s]", p->string);
    printf(" ");
    for (p = build_rev(S, 3); p; p = p->next) printf("[%s]", p->string);
    return 0;
}
"""
r = wc.c_run(EXAM_C)
assert r is None or r == "[hot][milk][] [][milk][hot]"

# ---------------------------------------------------------------- stage pieces
NEW = """Item *new_item(int data, Item *next)
{
    Item *t = (Item *)malloc(sizeof(Item));
    t->data = data;
    t->next = next;
    return t;
}"""
INS = """void insert_head(Item **head, int data)
{
    *head = new_item(data, *head);
}"""
SETC = """void set(int x)  { x = 5; }
void set2(int *x) { *x = 5; }"""
TAIL = """t = new_item(x, NULL);
if (head == NULL)
    head = tail = t;
else
{
    tail->next = t;
    tail = t;
}"""
BUILD = """Item *build(char **S, int n)
{
    Item *head = NULL, *tail = NULL, *t;
    int i;
    for (i = 0; i < n; i++)
    {
        t = new_item(first_word(S[i]), NULL);
        if (head == NULL) head = tail = t;
        else { tail->next = t; tail = t; }
    }
    return head;
}"""

HEAD, NUL, NEXT, TL, NEWI, INSH = "הֶד", "נָאל", "נֶקְסְט", "טֵייל", "נְיוּ אַייטֶם", "אִינְסֶרְט הֶד"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד ליצור איבר חדש, ולהכניס אותו לראש הרשימה או לסוף שלה."),
    P("נבין למה פונקציה שמשנה את הראש מקבלת מצביע למצביע, ונבנה רשימה מתוך שאלת מבחן.", hold=0.4),
], stage='<div class="kicker">L02 · רשימות מקושרות</div><h1>הכנסה לראש ולסוף</h1>'
         '<p>ליצור איבר, להכניס אותו לראש או לסוף הרשימה, ולהבין למה פונקציית הכנסה מקבלת Item**.</p>', layout="title")

new = Scene("new", "יצירת איבר", [
    P("איבר חדש לא נולד מעצמו. מקצים לו זיכרון, וממלאים את שני השדות שלו.", do=show("n-wrap")),
    P(f"נכתוב פונקציית עזר בשם {cc('new_item')}. היא מקבלת נתון, וגם את האיבר שיבוא אחריו.",
      say=f"נכתוב פונקציית עזר בשם {NEWI}. היא מקבלת נתון, וגם את האיבר שיבוא אחריו.", do=show("n-code-h1")),
    P(f"{cc('malloc')} מקצה בדיוק את הגודל של איבר אחד, ומחזיר את הכתובת שלו.",
      say="מָאלוֹק מקצה בדיוק את הגודל של איבר אחד, ומחזיר את הכתובת שלו.", do=hide("n-code-h1") + show("n-code-h3")),
    P("אחר כך ממלאים את הנתון, ואת המצביע לאיבר הבא.", do=hide("n-code-h3") + show("n-code-h4", "n-code-h5")),
    P("ומחזירים את הכתובת של האיבר החדש. מי שקרא לפונקציה יחליט איפה לחבר אותו.",
      do=hide("n-code-h4", "n-code-h5") + show("n-code-h6", "n-c1"), hold=0.4),
], stage=f'<div id="n-wrap" class="h">{wc.code("n-code", NEW, size=32)}</div>',
   panel=st.card("n-c1", "rule", f"🔑 {cc('new_item(data, next)')}: איבר חדש, שה-{cc('next')} שלו כבר מחובר"))

head = Scene("head", "הכנסה לראש", [
    P(f"הכנסה לראש היא שורה אחת: האיבר החדש מצביע על הראש הישן, ואז הוא הופך לראש.",
      do=show("h-code-h3")),
    P(f"נתחיל מרשימה ריקה: הראש שווה {cc('NULL')}.", say=f"נתחיל מרשימה ריקה: הראש שווה {NUL}.",
      do=hide("h-code-h3") + show("hc-hh")),
    P(f"מכניסים שש. נוצר איבר חדש, וה-{cc('next')} שלו מקבל את הראש הישן, כלומר {cc('NULL')}.",
      say=f"מכניסים שש. נוצר איבר חדש, וה{NEXT} שלו מקבל את הראש הישן, כלומר {NUL}.",
      do=hide("hc-hh") + show("hc-n1", "hc-z1", "hc-hx1")),
    P("ועכשיו הראש מקבל את הכתובת של האיבר החדש. ברשימה יש איבר אחד: שש.",
      do=hide("hc-hz", "hc-hx1") + show("hc-ha1")),
    P("מכניסים שתיים. האיבר החדש מצביע על הראש הנוכחי, כלומר על שש.", do=show("hc-n0", "hc-a0", "hc-hx0")),
    P("והראש עובר אל האיבר החדש. הרשימה עכשיו: שתיים, ואחריו שש.", do=hide("hc-ha1", "hc-hx0") + show("hc-ha", "h-c1")),
    P("הכנסנו שש ואחר כך שתיים, וקיבלנו את הסדר ההפוך. כל איבר חדש נכנס לפני כל הקודמים.", do=show("h-c2"), hold=0.4),
    P("ושימו לב שהסדר של שתי הפעולות חשוב: קודם מחברים את החדש לרשימה, ורק אז מזיזים את הראש.", do=show("h-c3")),
], stage='<div class="ll-stack">' + wc.code("h-code", INS, size=32)
         + ll.links("hc", [2, 6], start_hidden=("n0", "n1", "a0", "a1", "ha", "nl"), start_shown=("hz",), heads=[1])
         + '</div>',
   panel=st.card("h-c1", "ex", "הכנסנו 6 ואז 2: הרשימה 2 → 6")
         + st.card("h-c2", "rule", "🔑 הכנסה לראש הופכת את סדר ההכנסה")
         + st.card("h-c3", "trap", "⚠️ קודם מחברים את החדש לראש הישן, ורק אז מעדכנים את הראש"))

ref = Scene("ref", "למה Item**", [
    P(f"ועכשיו השאלה החשובה: למה הפרמטר הוא {cc('Item **head')}, עם שתי כוכביות?",
      say="ועכשיו השאלה החשובה: למה הפרמטר הוא אַייטֶם כוכבית כוכבית הֶד, עם שתי כוכביות?", do=show("r-c0")),
    P("בשפת סי כל פרמטר הוא עותק. נסתכל קודם על מספר רגיל.", do=show("r-wrap")),
    P(f"הפונקציה {cc('set')} משנה את העותק שלה, ואחרי הקריאה המשתנה של הקורא עדיין אפס.",
      say="הפונקציה סֶט משנה את העותק שלה, ואחרי הקריאה המשתנה של הקורא עדיין אפס.", do=show("r-code-h1", "r-c1")),
    P("כדי לשנות משתנה של הקורא, מעבירים את הכתובת שלו, וכותבים דרך כוכבית.",
      do=hide("r-code-h1") + show("r-code-h2", "r-c2")),
    P("ומצביע הוא משתנה כמו כל משתנה. הראש של הרשימה הוא משתנה מסוג מצביע לאיבר.", hold=0.3),
    P(f"לכן כשהפונקציה צריכה לשנות את הראש, הקורא מעביר את הכתובת שלו: {cc('insert_head(&h, 6)')}.",
      say=f"לכן כשהפונקציה צריכה לשנות את הראש, הקורא מעביר את הכתובת שלו: {INSH}, אמפרסנד אֵייץ', שש.",
      do=hide("r-code-h2") + show("r-c3")),
    P(f"ובתוך הפונקציה, {cc('*head')} הוא המשתנה של הקורא עצמו, ולא עותק שלו.",
      say=f"ובתוך הפונקציה, כוכבית {HEAD} הוא המשתנה של הקורא עצמו, ולא עותק שלו.", do=show("r-c4")),
    P(f"אילו הפרמטר היה רק {cc('Item *head')}, ההשמה הייתה משנה את העותק, והקורא לא היה רואה את האיבר החדש.",
      say=f"אילו הפרמטר היה רק אַייטֶם כוכבית {HEAD}, ההשמה הייתה משנה את העותק, והקורא לא היה רואה את האיבר החדש.",
      do=show("r-c5"), hold=0.4),
], stage=f'<div id="r-wrap" class="h">{wc.code("r-code", SETC, size=34)}</div>',
   panel=st.card("r-c0", "plain", f"{cc('void insert_head(Item **head, int data)')}")
         + st.card("r-c1", "ex", f"{cc('set(a)')}: הערך של {cc('a')} לא משתנה")
         + st.card("r-c2", "ex", f"{cc('set2(&a)')}: עכשיו {cc('a')} שווה 5")
         + st.card("r-c3", "rule", f"🔑 משנים את הראש? מעבירים {cc('&h')}")
         + st.card("r-c4", "rule", f"{cc('*head')} הוא {cc('h')} של הקורא")
         + st.card("r-c5", "trap", f"⚠️ עם {cc('Item *head')} רק העותק משתנה"))

tail = Scene("tail", "הכנסה לסוף", [
    P("ומה אם רוצים לשמור על סדר ההכנסה? מכניסים לסוף.", do=show("t-wrap")),
    P("בלי עזרה, צריך לעבור על כל הרשימה עד האיבר האחרון, וזה חוזר על עצמו בכל הכנסה.", do=show("t-c0")),
    P(f"לכן מחזיקים מצביע נוסף, {cc('tail')}, שמצביע תמיד על האיבר האחרון.",
      say=f"לכן מחזיקים מצביע נוסף, {TL}, שמצביע תמיד על האיבר האחרון.", hold=0.2),
    P("נכניס שש. הרשימה ריקה, ולכן אין אחרון שאפשר לחבר אליו.", do=show("t-code-h1", "tc-n0", "tc-z0")),
    P("זה המקרה המיוחד: גם הראש וגם הזנב מקבלים את האיבר החדש.",
      do=hide("t-code-h1", "tc-hz") + show("t-code-h2", "t-code-h3", "tc-ha", "tc-tl0")),
    P(f"נכניס שתיים. עכשיו יש אחרון: ה-{cc('next')} שלו מקבל את האיבר החדש.",
      say=f"נכניס שתיים. עכשיו יש אחרון: ה{NEXT} שלו מקבל את האיבר החדש.",
      do=hide("t-code-h2", "t-code-h3", "tc-z0") + show("tc-n1", "tc-z1", "t-code-h6", "tc-a0")),
    P("והזנב מתקדם אל האיבר החדש, שהוא עכשיו האחרון.", do=hide("t-code-h6", "tc-tl0") + show("t-code-h7", "tc-tl1")),
    P("ואותו דבר עם תשע: מחברים אותו אחרי האחרון, ומקדמים את הזנב.",
      do=hide("t-code-h7", "tc-z1", "tc-tl1") + show("tc-n2", "tc-z2", "tc-a1", "tc-tl2")),
    P("הרשימה: שש, שתיים, תשע. בדיוק סדר ההכנסה, וכל הכנסה עולה צעד אחד.", do=show("t-c1"), hold=0.4),
    P(f"והמלכודת: ברשימה ריקה הזנב שווה {cc('NULL')}. מי שכותב {cc('tail->next')} בלי לבדוק, ניגש דרך מצביע ריק.",
      say=f"והמלכודת: ברשימה ריקה הזנב שווה {NUL}. מי שכותב {TL} חץ {NEXT} בלי לבדוק, ניגש דרך מצביע ריק.",
      do=show("t-code-h2", "t-c2"), hold=0.4),
], stage='<div class="ll-stack">' + f'<div id="t-wrap" class="h">{wc.code("t-code", TAIL, size=28)}</div>'
         + ll.links("tc", T_IN, markers=[("tl", "tail")], start_shown=("hz",),
                    start_hidden=("n0", "n1", "n2", "a0", "a1", "a2", "ha", "nl"), maxw=900) + '</div>',
   panel=st.card("t-c0", "plain", "בלי מצביע לאחרון: מעבר על כל הרשימה בכל הכנסה")
         + st.card("t-c1", "rule", f"🔑 {cc('tail->next = t;')} ואז {cc('tail = t;')}")
         + st.card("t-c2", "trap", f"⚠️ רשימה ריקה: {cc('head = tail = t;')}"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מקבלים מערך מחרוזות, ובונים ממנו רשימה מקושרת של מחרוזות.", do=show("e-q")),
    P(f"האיבר ה-{cc('i')} מתחילת הרשימה מקבל מחרוזת חדשה: המילה הראשונה של המחרוזת ה-{cc('i')} במערך.",
      say="האיבר האַיי מתחילת הרשימה מקבל מחרוזת חדשה: המילה הראשונה של המחרוזת האַיי במערך.", do=show("e-s")),
    P("המילים \"מתחילת הרשימה\" הן הרמז: הרשימה בנויה בסדר של המערך.", do=show("e-c1")),
    P("נבנה אותה עם ראש וזנב, בדיוק כמו קודם.", do=show("e-wrap")),
    P(f"לכל מחרוזת יוצרים איבר. {cc('first_word')} מעתיקה למחרוזת חדשה את התווים עד הרווח הראשון, או עד סוף המחרוזת.",
      say="לכל מחרוזת יוצרים איבר. פונקציית עזר מעתיקה למחרוזת חדשה את התווים עד הרווח הראשון, או עד סוף המחרוזת.",
      do=show("e-code-h7")),
    P("במחרוזת הראשונה המילה הראשונה היא הוֹט. האיבר הראשון הוא גם הראש וגם הזנב.",
      say="במחרוזת הראשונה המילה הראשונה היא הוֹט. האיבר הראשון הוא גם הראש וגם הזנב.",
      do=hide("e-code-h7", "ec-hz") + show("e-code-h8", "ec-n0", "ec-z0", "ec-ha", "ec-tl0")),
    P("מִילְק נכנס אחרי הזנב, והזנב מתקדם.", say="מִילְק נכנס אחרי הזנב, והזנב מתקדם.",
      do=hide("e-code-h8", "ec-z0", "ec-tl0") + show("e-code-h9", "ec-n1", "ec-z1", "ec-a0", "ec-tl1")),
    P("המחרוזת השלישית ריקה, ולכן גם המילה ריקה. ובכל זאת נוצר בשבילה איבר, כמו שהשאלה דורשת.",
      do=hide("ec-z1", "ec-tl1") + show("ec-n2", "ec-z2", "ec-a1", "ec-tl2")),
    P("ובסוף מחזירים את הראש, לא את הזנב.", do=hide("e-code-h9") + show("e-code-h11"), hold=0.3),
    P("ועכשיו המלכודת: מי שמכניס כל איבר לראש מקבל את הרשימה ההפוכה. המילה הראשונה של המערך תהיה בסוף.",
      do=show("e-t")),
    P("בפתרון הרשמי משתמשים באיבר עזר ראשון שמוקצה ומשוחרר בסוף, אבל הרעיון זהה: תמיד מחברים בסוף הרשימה.",
      do=hide("e-code-h11"), hold=0.4),
], stage='<div class="ll-stack">' + f'<div id="e-wrap" class="h">{wc.code("e-code", BUILD, size=25)}</div>'
         + ll.links("ec", ["hot", "milk", '""'], markers=[("tl", "tail")], start_shown=("hz",),
                    start_hidden=("n0", "n1", "n2", "a0", "a1", "a2", "ha", "nl"), maxw=880, dw=112) + '</div>',
   panel=f'<div class="qstem" id="e-q"><span class="qid">{Q["id"]}</span>בונים רשימה: האיבר ה-{cc("i")} מתחילתה '
         f'מקבל את המילה הראשונה של {cc("S[i]")}.</div>'
         + st.card("e-s", "plain", cc('S = {"hot tea", "milk", ""}'))
         + st.card("e-c1", "rule", "🔑 \"מתחילת הרשימה\": אותו סדר כמו במערך")
         + st.card("e-t", "trap", "⚠️ הכנסה לראש: הרשימה יוצאת הפוכה"))

recap = Scene("recap", "סיכום", [
    P(f"לסיכום: איבר חדש נוצר עם {cc('malloc')}, וממלאים את הנתון ואת ה-{cc('next')}.",
      say=f"לסיכום: איבר חדש נוצר עם מָאלוֹק, וממלאים את הנתון ואת ה{NEXT}.", do=show("s-1")),
    P("הכנסה לראש: החדש מצביע על הראש הישן ואז הופך לראש. הסדר יוצא הפוך.", do=show("s-2")),
    P(f"פונקציה שמשנה את הראש מקבלת {cc('Item **')}, והקורא מעביר את הכתובת של הראש.",
      say="פונקציה שמשנה את הראש מקבלת אַייטֶם כוכבית כוכבית, והקורא מעביר את הכתובת של הראש.", do=show("s-3")),
    P("והכנסה לסוף שומרת על הסדר: מחזיקים זנב, ומטפלים לחוד ברשימה ריקה. נתראה בשלב הבא.", do=show("s-4"), hold=0.6),
], stage='<div class="ll-stack">' + ll.links("rc", [6, 2, 9], markers=[("tl", "tail")], start_shown=("tl2",), maxw=900)
         + '</div>',
   panel=st.card("s-1", "rule", f"🔑 {cc('new_item(data, next)')}")
         + st.card("s-2", "rule", f"🔑 {cc('*head = new_item(data, *head);')}")
         + st.card("s-3", "rule", f"🔑 {cc('insert_head(&h, x)')}")
         + st.card("s-4", "trap", f"⚠️ זנב: {cc('tail->next = t; tail = t;')} ורשימה ריקה לחוד"))

VIDEO = Video("L02", "linked_lists", "הכנסה לראש ולסוף", [title, new, head, ref, tail, exam, recap],
              bank={"19S-A-Q2": None})
