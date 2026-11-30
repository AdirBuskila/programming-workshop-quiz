# -*- coding: utf-8 -*-
"""L05 · בניית רשימה חדשה ושמירת סדר — video script (build: tools/video/vid.py L05).

Source: courses/linked_lists/C05.js (lesson + goal: build a new list from input, keep the original order, and tell
"relink the existing items" from "create a new list"). Exam anchor: 24B-B-Q1 (numSeparation: classify an array into
an array of lists by digit count), an open question (bank key None) that no guided quiz uses. Solved in full on new
data A = {5, 1200, -34, 7, 61} (the official example is not used): helper digitsNumber with abs, max digits, calloc of
the pointer array (so a missing digit count stays NULL), head insertion (the question says the order inside a list
does not matter and forbids scanning to the end). The official solution walks A from the end to keep the order; the
video inserts forward and says the lists come out reversed, which the question allows.
Avoided on purpose: every C05 quiz case (forward + insert_head on 1..6; the evens/dummy blank; the malloc count of
evens on 1..7; the from_array loop bug; the 5-append scan count). The dummy item is only named, its code is not shown.
Worked example: the multiples of 3 of 9 -> 4 -> 6 -> 7 -> 3, copied in order with head/tail (new items). Boss items
25B-A-Q1, 25B-B-Q1, 20B-A-Q2, 20B-B-Q2 are not touched. Every result is computed here and checked with clang.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_linked_lists as ll
from w_code import cc

# ---------------------------------------------------------------- data (verified)
SRC = [9, 4, 6, 7, 3]
DST = [v for v in SRC if v % 3 == 0]
assert DST == [9, 6, 3]
PRE = r"""#include <stdio.h>
#include <stdlib.h>
typedef struct item { int data; struct item *next; } Item;
Item *new_item(int data, Item *next) { Item *t = (Item *)malloc(sizeof(Item)); t->data = data; t->next = next; return t; }
int mallocs = 0;
"""
COPY = """Item *head = NULL, *tail = NULL, *t, *p;
for (p = src; p; p = p->next)
    if (p->data % 3 == 0)
    {
        t = new_item(p->data, NULL);
        if (head == NULL) head = tail = t;
        else { tail->next = t; tail = t; }
    }"""
r = wc.c_run(PRE + "int main(void){ int v[] = {9, 4, 6, 7, 3}, i; Item *src = NULL;\n"
                   "for (i = 4; i >= 0; i--) src = new_item(v[i], src);\n{ " + COPY.replace("t = new_item", "mallocs++; t = new_item")
             + "\nfor (p = head; p; p = p->next) printf(\"%d \", p->data); printf(\"| %d \", mallocs);\n"
               "for (p = src; p; p = p->next) printf(\"%d \", p->data); }\nreturn 0; }")
assert r is None or r == "9 6 3 | 3 9 4 6 7 3"

# exam 24B-B-Q1
Q = BANK["24B-B-Q1"]
assert "correctId" not in Q and "numSeparation" in Q["question"] and "digitsNumber" in Q["question"]
assert "סדר האיברים ברשימות אינו משנה" in Q["question"]
SOL = Q["solution"]
assert "abs(num)" in SOL and "calloc(max_dig_num, sizeof(Item*))" in SOL and "for (i = sz - 1; i >= 0; i--)" in SOL
A = [5, 1200, -34, 7, 61]


def digits(x):
    return len(str(abs(x)))


D = [digits(x) for x in A]
assert D == [1, 4, 2, 1, 2]
MAXD = max(D)
L = [[] for _ in range(MAXD)]
for x in A:                       # head insertion, walking A forward
    L[digits(x) - 1].insert(0, x)
assert MAXD == 4 and L == [[7, 5], [61, -34], [], [1200]]
assert not (-34 > 9)      # without abs, the loop stops at once: -34 counted as 1 digit (wrong list)
EXAM = """int digitsNumber(int num)
{
    int count = 1;
    num = abs(num);
    while (num > 9) { count++; num /= 10; }
    return count;
}
Item **numSeparation(int *A, int sz, int *p_size)
{
    int i, max = 1;
    Item **L;
    for (i = 0; i < sz; i++)
        if (digitsNumber(A[i]) > max)
            max = digitsNumber(A[i]);
    L = (Item **)calloc(max, sizeof(Item *));
    for (i = 0; i < sz; i++)
        insert_head(&L[digitsNumber(A[i]) - 1], A[i]);
    *p_size = max;
    return L;
}"""
r = wc.c_run(PRE + "#include <stdlib.h>\nvoid insert_head(Item **head, int data) { *head = new_item(data, *head); }\n" + EXAM
             + "\nint main(void){ int A[] = {5, 1200, -34, 7, 61}, n, i; Item **L = numSeparation(A, 5, &n), *p;\n"
               "printf(\"%d \", n); for (i = 0; i < n; i++) { if (!L[i]) printf(\"NULL\"); for (p = L[i]; p; p = p->next)"
               " printf(\"%d,\", p->data); printf(\" \"); } return 0; }")
assert r is None or r == "4 7,5, 61,-34, NULL 1200,"

# ---------------------------------------------------------------- stage pieces
PP, TL, NUL = "פִּי", "טֵייל", "נָאל"
EMPTY_BUILD = ("n0", "n1", "n2", "a0", "a1", "a2", "ha", "nl")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("הרבה שאלות מבקשות להחזיר רשימה חדשה, שנבנית מתוך רשימה או מערך שכבר קיימים."),
    P("בסרטון הזה נבנה רשימה חדשה בלי להפוך את הסדר, ונפתור שאלת מבחן שלמה.", hold=0.4),
], stage='<div class="kicker">L05 · רשימות מקושרות</div><h1>בניית רשימה חדשה ושמירת סדר</h1>'
         '<p>לבנות רשימה חדשה מתוך קלט, לשמור על הסדר המקורי, ולהבדיל בין חיבור מחדש ליצירת איברים.</p>', layout="title")

copy = Scene("copy", "העתקה בסדר", [
    P("המשימה: להעתיק לרשימה חדשה את כל הערכים שמתחלקים בשלוש, באותו סדר שבו הם מופיעים.", do=show("c-wrap")),
    P("אם נכניס כל ערך לראש הרשימה החדשה, נקבל את הסדר ההפוך. לכן נבנה עם ראש וזנב.", do=show("c-c0")),
    P("תשע מתחלק בשלוש. נוצר איבר חדש, והוא גם הראש וגם הזנב של הרשימה החדשה.",
      do=show("cs-p0", "c-code-h5", "cd-n0", "cd-z0", "cd-ha", "cd-tl0") + hide("cd-hz")),
    P(f"שימו לב שיש כאן שני מצביעים נפרדים: {cc('p')} עובר על המקור, והזנב שייך לרשימה החדשה.",
      say="שימו לב שיש כאן שני מצביעים נפרדים: פִּי עובר על המקור, והזנב שייך לרשימה החדשה.", hold=0.2),
    P("ארבע לא מתחלק בשלוש. ממשיכים.", do=hide("cs-p0", "c-code-h5") + show("cs-p1", "c-code-h3")),
    P("שש מתחלק. האיבר החדש מתחבר אחרי הזנב, והזנב מתקדם.",
      do=hide("cs-p1", "c-code-h3", "cd-z0", "cd-tl0") + show("cs-p2", "c-code-h7", "cd-n1", "cd-z1", "cd-a0", "cd-tl1")),
    P("שבע לא. ושלוש כן: גם הוא מתחבר בסוף.",
      do=hide("cs-p2", "cd-z1", "cd-tl1") + show("cs-p4", "cd-n2", "cd-z2", "cd-a1", "cd-tl2")),
    P("הרשימה החדשה: תשע, שש, שלוש. בדיוק הסדר המקורי.", do=hide("cs-p4", "c-code-h7") + show("cs-p5", "c-c1"), hold=0.3),
    P("ושימו לב: הרשימה המקורית לא השתנתה בכלל. כל איבר ברשימה החדשה הוא איבר חדש, שנוצר עם מָאלוֹק.",
      do=show("c-c2")),
    P("בשלב הזה כדאי להכיר גם איבר דמה: איבר עזר בתחילת הרשימה החדשה, שחוסך את המקרה המיוחד של האיבר הראשון.",
      hold=0.4),
], stage='<div class="ll-stack" style="gap:10px">' + ll.links("cs", SRC, head="src", markers=[("p", "p")])
         + ll.links("cd", DST, markers=[("tl", "tail")], start_shown=("hz",), start_hidden=EMPTY_BUILD, maxw=720) + '</div>',
   panel=f'<div id="c-wrap" class="h">{wc.code("c-code", COPY, size=19)}</div>'
         + st.card("c-c0", "trap", "⚠️ מעבר קדימה + הכנסה לראש = סדר הפוך")
         + st.card("c-c1", "ex", "9 → 4 → 6 → 7 → 3 נותנת 9 → 6 → 3")
         + st.card("c-c2", "rule", "🔑 \"צור רשימה חדשה\": איבר חדש לכל ערך"))

words = Scene("words", "חדש או חיבור מחדש", [
    P("ובשאלות מבחן יש שני ניסוחים שחשוב להבדיל ביניהם.", do=show("w-1")),
    P(f"\"צור רשימה חדשה\": כל איבר בה מוקצה מחדש, והקלט נשאר כמו שהוא.",
      do=show("w-c1")),
    P(f"\"אל תקצה איברים חדשים\": לוקחים את האיברים הקיימים, ומשנים רק את שדות ה-{cc('next')} שלהם.",
      say="\"אל תקצה איברים חדשים\": לוקחים את האיברים הקיימים, ומשנים רק את שדות הנֶקְסְט שלהם.", do=show("w-c2")),
    P("במקרה השני הרשימה המקורית מתפרקת, ואין אף קריאה להקצאה. מי שמקצה שם בכל זאת, מפספס את הדרישה.",
      do=show("w-c3"), hold=0.3),
    P("למשל: \"פצלו את הרשימה לשתי רשימות, בלי להקצות\". כל איבר עובר לאחת הרשימות, ורק החצים שלו משתנים.",
      do=show("w-c4")),
    P("טיפ לבדיקה: ספרו בתשובה שלכם את הקריאות להקצאה. בשאלה כזו המספר צריך להיות אפס.", hold=0.4),
], stage='<div class="ll-stack">' + st.card("w-1", "plain", "<b>שני ניסוחים, שני פתרונות שונים</b>") + '</div>',
   panel=st.card("w-c1", "rule", f"🔑 \"צור רשימה חדשה\": {cc('malloc')} לכל איבר")
         + st.card("w-c2", "rule", f"🔑 \"אל תקצה איברים חדשים\": משנים רק {cc('next')}")
         + st.card("w-c4", "ex", "פיצול בלי הקצאות: אותם איברים, חצים חדשים")
         + st.card("w-c3", "trap", f"⚠️ \"אל תקצה\" + {cc('malloc')} = לא עונה על השאלה"))

LS = '<div class="ll-row" style="gap:16px">'
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מקבלים מערך של מספרים, ומסווגים אותם לרשימות לפי מספר הספרות.", do=show("e-q", "e-a")),
    P("רשימה מספר אפס לחד ספרתיים, רשימה מספר אחת לדו ספרתיים, וכן הלאה. מחזירים מערך של רשימות, ואת הגודל שלו.",
      do=show("e-grid")),
    P(f"השאלה דורשת פונקציית עזר שסופרת ספרות. היא מחלקת בעשר כל עוד המספר גדול מתשע.",
      do=show("e-wrap", "e-code-h5")),
    P(f"ומלכודת ראשונה: מספר שלילי. מינוס שלושים וארבע לא גדול מתשע, ובלי ערך מוחלט נקבל ספרה אחת.",
      do=hide("e-code-h5") + show("e-code-h4", "e-t1")),
    P("עם ערך מוחלט: שלושים וארבע גדול מתשע, ספירה שתיים. שלוש לא גדול מתשע, ועוצרים. שתי ספרות.",
      do=hide("e-code-h4")),
    P("ואלף מאתיים: מאה עשרים, שתים עשרה, אחת. ארבע ספרות.", hold=0.2),
    P("הצעד הראשון: מעבר על המערך, ומציאת מספר הספרות הגדול ביותר. כאן אלף מאתיים: ארבע ספרות.",
      do=show("e-code-h12", "e-code-h13", "e-code-h14")),
    P(f"ולכן מקצים מערך של ארבעה מצביעים, עם {cc('calloc')}. כולם מתחילים ב-{cc('NULL')}: ארבע רשימות ריקות.",
      say=f"ולכן מקצים מערך של ארבעה מצביעים, עם קָאלוֹק. כולם מתחילים ב{NUL}: ארבע רשימות ריקות.",
      do=hide("e-code-h12", "e-code-h13", "e-code-h14") + show("e-code-h15")),
    P("עכשיו כל מספר נכנס לרשימה שלו. השאלה אומרת שהסדר בתוך רשימה לא משנה, ולכן הכנסה לראש מספיקה.",
      do=hide("e-code-h15") + show("e-code-h17")),
    P("חמש לרשימה אפס, ואלף מאתיים לרשימה שלוש.",
      do=show("a-c0", "g0-n1", "g0-z1", "g0-ha1", "a-c1", "g3-n0", "g3-z0", "g3-ha") + hide("g0-hz", "g3-hz")),
    P("מינוס שלושים וארבע לרשימה אחת, בזכות הערך המוחלט.",
      do=hide("a-c0", "a-c1") + show("a-c2", "g1-n1", "g1-z1", "g1-ha1") + hide("g1-hz")),
    P("שבע נכנס לפני חמש, ושישים ואחת לפני מינוס שלושים וארבע.",
      do=hide("a-c2", "g0-ha1", "g1-ha1") + show("a-c3", "a-c4", "g0-n0", "g0-a0", "g0-ha", "g1-n0", "g1-a0", "g1-ha")),
    P(f"ורשימה שתיים נשארה {cc('NULL')}: אין אף מספר עם שלוש ספרות. בדיוק מה שהשאלה מבקשת.",
      say=f"ורשימה שתיים נשארה {NUL}: אין אף מספר עם שלוש ספרות. בדיוק מה שהשאלה מבקשת.",
      do=hide("a-c3", "a-c4", "e-code-h17") + show("g2-hh", "e-code-h18"), hold=0.3),
    P("המלכודת השנייה: הכנסה לסוף בלי מצביע לאחרון סורקת כל רשימה מההתחלה. השאלה אוסרת את זה במפורש.",
      do=hide("g2-hh", "e-code-h18") + show("e-t2")),
    P(f"ואת הגודל, ארבע, מחזירים דרך המצביע {cc('p_size')}, כי ערך ההחזרה כבר תפוס על ידי המערך.",
      say="ואת הגודל, ארבע, מחזירים דרך המצביע פִּי סַייז, כי ערך ההחזרה כבר תפוס על ידי המערך.", do=show("e-code-h18")),
    P("לכן או הכנסה לראש, או מערך עזר של זנבות. בפתרון הרשמי עוברים על המערך מהסוף, וכך גם הסדר נשמר.", hold=0.4),
], stage='<div class="ll-stack" style="gap:8px">'
         + f'<div id="e-a" class="h">{ll.cells("a", A, "A", hidden_vals=False, w=92)}</div>'
         + f'<div id="e-grid" class="h ll-stack" style="gap:0">'
         + LS + ll.links("g0", L[0], head="L[0]", heads=[1], start_shown=("hz",),
                         start_hidden=("n0", "n1", "a0", "a1", "ha", "nl"), maxw=500)
         + ll.links("g1", L[1], head="L[1]", heads=[1], start_shown=("hz",),
                    start_hidden=("n0", "n1", "a0", "a1", "ha", "nl"), maxw=500) + '</div>'
         + LS + ll.links("g2", [], head="L[2]", maxw=187)
         + ll.links("g3", L[3], head="L[3]", start_shown=("hz",), start_hidden=("n0", "a0", "ha", "nl"), maxw=343)
         + '</div></div>'
         + '<div class="ll-row" style="gap:12px">' + st.card("e-t1", "trap", f"⚠️ שלילי: בלי {cc('abs')} נספרת ספרה אחת")
         + st.card("e-t2", "trap", "⚠️ אסור לסרוק עד הסוף בכל הכנסה") + '</div></div>',
   panel=f'<div class="qstem" id="e-q" style="font-size:28px"><span class="qid">{Q["id"]}</span>{cc("L[i]")}: '
         f'הרשימה של המספרים עם {cc("i+1")} ספרות.</div>'
         + f'<div id="e-wrap" class="h">{wc.code("e-code", EXAM, size=17)}</div>')

recap = Scene("recap", "סיכום", [
    P("לסיכום: מעבר קדימה עם הכנסה לראש הופך את הסדר.", do=show("s-1")),
    P("כדי לשמור על הסדר: ראש וזנב, איבר דמה, או מעבר על הקלט מהסוף.", do=show("s-2")),
    P(f"\"צור רשימה חדשה\" פירושו {cc('malloc')} לכל איבר, ו\"אל תקצה\" פירושו לחבר מחדש את הקיימים.",
      say="\"צור רשימה חדשה\" פירושו מָאלוֹק לכל איבר, ו\"אל תקצה\" פירושו לחבר מחדש את הקיימים.", do=show("s-3")),
    P(f"ומערך של רשימות מקצים עם {cc('calloc')}, כדי שכל רשימה תתחיל ריקה. נתראה בשלב הבא.",
      say="ומערך של רשימות מקצים עם קָאלוֹק, כדי שכל רשימה תתחיל ריקה. נתראה בשלב הבא.", do=show("s-4"), hold=0.6),
], stage='<div class="ll-stack">' + ll.links("rc", DST, markers=[("tl", "tail")], start_shown=("tl2",), maxw=900) + '</div>',
   panel=st.card("s-1", "trap", "⚠️ קדימה + לראש = הפוך")
         + st.card("s-2", "rule", "🔑 שומרים סדר: זנב, דמה, או מהסוף")
         + st.card("s-3", "rule", f"🔑 חדש = {cc('malloc')}; \"אל תקצה\" = רק {cc('next')}")
         + st.card("s-4", "rule", f"🔑 {cc('calloc(max, sizeof(Item *))')}: כל הרשימות ריקות"))

VIDEO = Video("L05", "linked_lists", "בניית רשימה חדשה ושמירת סדר", [title, copy, words, exam, recap],
              bank={"24B-B-Q1": None})
