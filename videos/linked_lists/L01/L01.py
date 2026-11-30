# -*- coding: utf-8 -*-
"""L01 · איבר, ראש ומעבר ראשון — video script (build: tools/video/vid.py L01).

Source: courses/linked_lists/C01.js (lesson + goal). Exam anchor: 22B-A-Q2 (a number kept digit by digit in a list,
List_num_add), an open question (bank key None) that no guided quiz uses; the video solves only its first step, reading
the number from the list, and the trap of walking with head itself (the official solution walks the list again from
head afterwards). Its bank "steps" (how many nodes to add, where to add them) are not answered.
Avoided on purpose: every C01 quiz case (the list 3 → 5 → 2 → 4: its sum and head->next->next->data; the anonymous
typedef with Item *next shown as code; the iteration count on an empty list), the C03 counting/last-node/search cases,
and the boss items 25B-A-Q1, 25B-B-Q1, 20B-A-Q2, 20B-B-Q2. The lesson's own rules (struct item *next, p stops at
NULL, head->data on an empty list) are taught as rules, with new data.
Worked examples: the print loop on 7 → 1 → 9, and the maximum of 4 → 11 → 6 → 8 (not a quiz topic in any level).
Every printed value is computed here, and checked by compiling the C with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_linked_lists as ll
from w_code import cc

# ---------------------------------------------------------------- data (verified)
A = [7, 1, 9]
ADDR = ll.ADDRS[:3]
assert len(set(ADDR)) == 3 and ADDR != sorted(ADDR)                 # scattered, no order
PRINT_BODY = 'Item *p;\n        for (p = head; p; p = p->next)\n            printf("%d ", p->data);'
OUT_A = [str(v) for v in A]
r = wc.c_run(ll.c_list(A, PRINT_BODY))
assert r is None or r.split() == OUT_A
r = wc.c_run(ll.c_list(A, 'printf("%d %d", head->data, head->next->data);'))
assert r is None or r.split() == ["7", "1"]
assert (A[0], A[1]) == (7, 1)                                       # head->data, head->next->data

B = [4, 11, 6, 8]
m, M_TRACE = B[0], [B[0]]
for v in B[1:]:
    if v > m:
        m = v
    M_TRACE.append(m)
assert m == max(B) == 11 and M_TRACE == [4, 11, 11, 11]
MAX_BODY = ('Item *p; int m = head->data;\n        for (p = head->next; p; p = p->next)\n'
            '            if (p->data > m) m = p->data;\n        printf("%d", m);')
r = wc.c_run(ll.c_list(B, MAX_BODY))
assert r is None or r == "11"

# exam 22B-A-Q2: the number 9994, read from the list
Q = BANK["22B-A-Q2"]
assert "9994" in Q["question"] and "List_num_add" in Q["question"] and "correctId" not in Q
SOL = Q["solution"].replace(" ", "")
assert "number=number*10+node->data;" in SOL and SOL.count("node=head;") >= 2   # read from head, later walk again from head
D = [9, 9, 9, 4]
num, N_TRACE = 0, [0]
for d in D:
    num = num * 10 + d
    N_TRACE.append(num)
assert N_TRACE == [0, 9, 99, 999, 9994]
READ_BODY = ('Item *node = head; int number = 0;\n        while (node) { number = number * 10 + node->data; '
             'node = node->next; }\n        printf("%d", number);')
r = wc.c_run(ll.c_list(D, READ_BODY))
assert r is None or r == "9994"
r = wc.c_run(ll.c_list(D, 'while (head) head = head->next;\n        printf("%d", head == NULL);'))
assert r is None or r == "1"                                        # the trap: walking with head ends at NULL

# ---------------------------------------------------------------- stage pieces
STRUCT = """typedef struct item
{
    int data;
    struct item *next;
} Item;"""
LOOP = """Item *p;
for (p = head; p; p = p->next)
    printf("%d ", p->data);"""
MAXC = """Item *p; int m = head->data;
for (p = head->next; p; p = p->next)
    if (p->data > m)
        m = p->data;"""
READ = """Item *node = head;
int number = 0;
while (node)
{
    number = number * 10 + node->data;
    node = node->next;
}"""

# spoken forms (no Latin letters in say=)
HEAD, PP, NEXT, NUL, NODE = "הֶד", "פִּי", "נֶקְסְט", "נָאל", "נוֹד"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את הרשימה המקושרת: ממה בנוי איבר, מה זה ראש, ואיך יודעים איפה היא נגמרת."),
    P("נעבור על רשימה בלולאה צעד אחר צעד, ונפתור חלק משאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">L01 · רשימות מקושרות</div><h1>איבר, ראש ומעבר ראשון</h1>'
         '<p>להגדיר איבר ברשימה מקושרת, להבין מה זה ראש ו-NULL, ולעבור על כל האיברים בלולאה.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("במערך, כל האיברים יושבים בזיכרון בבלוק אחד רציף.", do=show("i-c1")),
    P("ברשימה מקושרת, כל איבר מוקצה לחוד, במקום אחר בזיכרון.", do=show("c1")),
    P("הכתובות כאן מפוזרות, ואין ביניהן שום סדר.", do=show("c1-ad")),
    P("אז איך יודעים מי בא אחרי מי? כל איבר שומר שני דברים.", do=show("i-c2")),
    P("את הנתון עצמו, ואת הכתובת של האיבר הבא.", do=show("c1-hd0", "c1-hx0")),
    P(f"באיבר הראשון הנתון הוא שבע, ובשדה השני כתובת האיבר שמכיל אחת: {cc(ADDR[1])}.",
      say="באיבר הראשון הנתון הוא שבע, ובשדה השני כתובת האיבר שמכיל אחת.", do=show("c1-hn1"), hold=0.3),
    P("החצים בציור הם בדיוק הכתובות האלה. ככה האיברים נקשרים לשרשרת.", do=hide("c1-hd0", "c1-hx0", "c1-hn1")),
], stage='<div class="ll-stack">' + ll.chain("c1", A, addrs=ADDR, hidden=True) + '</div>',
   panel=st.card("i-c1", "plain", "מערך: בלוק אחד רציף בזיכרון")
         + st.card("i-c2", "ex", "איבר ברשימה: <b>נתון</b> + <b>כתובת האיבר הבא</b>"))

struct = Scene("struct", "הגדרת האיבר", [
    P("בשפת סי, איבר הוא מבנה. כך מגדירים אותו.", do=show("s-wrap")),
    P(f"השדה {cc('data')} הוא הנתון, כאן מספר שלם.", say="השדה דֵּיטָה הוא הנתון, כאן מספר שלם.", do=show("s-code-h3")),
    P(f"והשדה {cc('next')} הוא מצביע לאיבר מאותו סוג בדיוק.", say=f"והשדה {NEXT} הוא מצביע לאיבר מאותו סוג בדיוק.",
      do=hide("s-code-h3") + show("s-code-h4")),
    P(f"שימו לב איך כתוב הטיפוס שלו: {cc('struct item *')}, ולא {cc('Item')}.",
      say="שימו לב איך כתוב הטיפוס שלו: סְטְרַקְט אַייטֶם כוכבית, ולא אַייטֶם עם אות גדולה."),
    P(f"הסיבה: השם {cc('Item')} נוצר רק בסוף ההגדרה, בשורה האחרונה.",
      say="הסיבה: השם אַייטֶם, עם אות גדולה, נוצר רק בסוף ההגדרה, בשורה האחרונה.", do=hide("s-code-h4") + show("s-code-h5")),
    P(f"ולכן בתוך ההגדרה משתמשים בשם של המבנה עצמו: {cc('item')}. בשביל זה נתנו לו שם.",
      say="ולכן בתוך ההגדרה משתמשים בשם של המבנה עצמו: אַייטֶם, עם אות קטנה. בשביל זה נתנו לו שם.",
      do=hide("s-code-h5") + show("s-code-h1", "s-r1"), hold=0.5),
], stage=f'<div id="s-wrap" class="h">{wc.code("s-code", STRUCT, size=38)}</div>',
   panel=st.card("s-r1", "rule", f"🔑 בתוך המבנה: {cc('struct item *next;')}<br>השם {cc('Item')} קיים רק אחרי ה-typedef"))

head = Scene("head", "ראש ו-NULL", [
    P("את הרשימה כולה מחזיק מצביע אחד: מצביע לאיבר הראשון. קוראים לו ראש.", do=show("c2-hh")),
    P("אין בשום מקום משתנה ששומר את האורך. אז איך יודעים איפה הרשימה נגמרת?", do=hide("c2-hh")),
    P(f"השדה {cc('next')} של האיבר האחרון שווה {cc('NULL')}: אין אחריו אף איבר.",
      say=f"השדה {NEXT} של האיבר האחרון שווה {NUL}: אין אחריו אף איבר.", do=show("c2-hx2", "c2-null")),
    P(f"ורשימה ריקה היא פשוט ראש ששווה {cc('NULL')}.", say=f"ורשימה ריקה היא פשוט ראש ששווה {NUL}.",
      do=hide("c2-hx2", "c2-null") + show("h-c1"), hold=0.3),
    P(f"לשדות ניגשים דרך מצביע עם חץ. {cc('head->data')} הוא שבע.",
      say=f"לשדות ניגשים דרך מצביע עם חץ. {HEAD} חץ דֵּיטָה הוא שבע.", do=show("c2-hd0", "h-c2")),
    P(f"ו-{cc('head->next')} הוא האיבר השני, ולכן {cc('head->next->data')} הוא אחת.",
      say=f"ו{HEAD} חץ {NEXT} הוא האיבר השני, ולכן {HEAD} חץ {NEXT} חץ דֵּיטָה הוא אחת.",
      do=hide("c2-hd0") + show("c2-hd1", "h-c3"), hold=0.4),
], stage='<div class="ll-stack">' + ll.chain("c2", A) + '</div>',
   panel=st.card("h-c1", "rule", f"🔑 רשימה ריקה: {cc('head == NULL')}")
         + st.card("h-c2", "ex", f"{cc('head->data')} הוא 7")
         + st.card("h-c3", "ex", f"{cc('head->next->data')} הוא 1"))

loop = Scene("loop", "מעבר בלולאה", [
    P(f"הלולאה שתראו בכל שאלה: מתחילים עם {cc('p = head')}, והמצביע {cc('p')} עומד על האיבר הראשון.",
      say=f"הלולאה שתראו בכל שאלה: מתחילים עם {PP} שווה {HEAD}, והמצביע {PP} עומד על האיבר הראשון.", do=show("l-code-h2", "c3-p0")),
    P(f"התנאי הוא רק {cc('p')}, וזה קיצור של {cc('p != NULL')}.", say=f"התנאי הוא רק {PP}, וזה קיצור של {PP} שונה מ{NUL}."),
    P("המצביע לא ריק, ולכן מדפיסים את הנתון שלו: שבע.", do=hide("l-code-h2") + show("l-code-h3", "l-out-o0")),
    P(f"עכשיו {cc('p = p->next')}: המצביע מקבל את הכתובת שבשדה נקסט, ועובר לאיבר הבא.",
      say=f"עכשיו {PP} מקבל {PP} חץ {NEXT}: המצביע מקבל את הכתובת שבשדה {NEXT}, ועובר לאיבר הבא.",
      do=hide("l-code-h3", "c3-p0") + show("l-code-h2", "c3-p1")),
    P("הוא לא ריק, אז מדפיסים אחת.", do=hide("l-code-h2") + show("l-code-h3", "l-out-o1")),
    P("שוב מתקדמים, ומדפיסים תשע.", do=hide("c3-p1") + show("c3-p2", "l-out-o2")),
    P(f"עכשיו בשדה הבא של האיבר האחרון יש {cc('NULL')}, ולכן המצביע הופך ל-{cc('NULL')}.",
      say=f"עכשיו בשדה הבא של האיבר האחרון יש {NUL}, ולכן המצביע הופך ל{NUL}.",
      do=hide("c3-p2", "l-code-h3") + show("c3-p3", "l-code-h2")),
    P("התנאי נכשל והלולאה נגמרת. הפלט: שבע, אחת, תשע.", do=hide("l-code-h2"), hold=0.4),
    P(f"שימו לב: מי שזז הוא {cc('p')}. הראש לא זז בכלל, והרשימה נשארת שלמה.",
      say=f"שימו לב: מי שזז הוא {PP}. הראש לא זז בכלל, והרשימה נשארת שלמה.", do=show("l-c1")),
], stage='<div class="ll-stack">' + wc.code("l-code", LOOP, size=34) + ll.chain("c3", A)
         + ll.console("l-out", OUT_A) + '</div>',
   panel=st.card("l-c1", "rule", f"🔑 הולכים עם מצביע עזר {cc('p')}. הראש נשאר במקום"))

mx = Scene("max", "דוגמה: המקסימום", [
    P("דוגמה נוספת: נמצא את הערך הגדול ביותר ברשימה.", do=show("m-wrap")),
    P(f"מתחילים מהנתון של הראש: {cc('m')} שווה ארבע.", say="מתחילים מהנתון של הראש: אֶם שווה ארבע.",
      do=show("m-code-h1", "m-var-v0", "c4-hd0")),
    P("והלולאה מתחילה מהאיבר השני, כי את הראשון כבר לקחנו בחשבון.",
      do=hide("m-code-h1", "c4-hd0") + show("m-code-h2", "c4-p1")),
    P(f"אחת עשרה גדול מארבע, ולכן {cc('m')} מתעדכן לאחת עשרה.", say="אחת עשרה גדול מארבע, ולכן אֶם מתעדכן לאחת עשרה.", do=hide("m-code-h2", "m-var-v0") + show("m-code-h4", "m-var-v1")),
    P("שש לא גדול מאחת עשרה. ממשיכים.", do=hide("c4-p1", "m-code-h4") + show("c4-p2", "m-code-h3")),
    P(f"וגם שמונה לא. {cc('m')} נשאר אחת עשרה.", say="וגם שמונה לא. אֶם נשאר אחת עשרה.", do=hide("c4-p2") + show("c4-p3")),
    P(f"המצביע הגיע ל-{cc('NULL')}, והתשובה היא אחת עשרה.", say=f"המצביע הגיע ל{NUL}, והתשובה היא אחת עשרה.",
      do=hide("c4-p3", "m-code-h3") + show("c4-p4"), hold=0.4),
    P(f"אבל השורה הראשונה ניגשת ל-{cc('head->data')}. היא מניחה שהרשימה לא ריקה.",
      say=f"אבל השורה הראשונה ניגשת ל{HEAD} חץ דֵּיטָה. היא מניחה שהרשימה לא ריקה.", do=show("m-code-h1", "l2-c2")),
    P(f"אם הראש שווה {cc('NULL')}, זו גישה דרך מצביע ריק, והתוכנית קורסת. בודקים קודם.",
      say=f"אם הראש שווה {NUL}, זו גישה דרך מצביע ריק, והתוכנית קורסת. בודקים קודם.", hold=0.4),
], stage='<div class="ll-stack">' + f'<div id="m-wrap" class="h">{wc.code("m-code", MAXC, size=32)}</div>'
         + ll.chain("c4", B) + '</div>',
   panel=ll.var("m-var", "m", ["4", "11"])
         + st.card("l2-c2", "trap", f"⚠️ {cc('head->data')} כש-{cc('head == NULL')}: קריסה. בודקים קודם שהרשימה לא ריקה"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מספר שלם חיובי שמור ברשימה מקושרת, ספרה אחת בכל איבר.", do=show("c5")),
    P("הספרה המשמעותית ביותר נמצאת בראש. כאן המספר תשעת אלפים תשע מאות תשעים וארבע."),
    P(f"צריך לכתוב פונקציה שמגדילה את המספר ב-{cc('N')}, ומעדכנת את אותה רשימה.",
      say="צריך לכתוב פונקציה שמגדילה את המספר באֶן, ומעדכנת את אותה רשימה."),
    P("והשאלה דורשת להגדיר את טיפוס האיבר מעל הפונקציה. זה בדיוק המבנה שראינו.", do=show("e-c0"), hold=0.3),
    P("הצעד הראשון בפתרון הרשמי: לקרוא את המספר מתוך הרשימה. זה מעבר אחד.", do=show("e-wrap")),
    P(f"{cc('number')} מתחיל באפס, ומצביע עזר בשם {cc('node')} מתחיל בראש.",
      say=f"נַאמְבֶּר מתחיל באפס, ומצביע עזר בשם {NODE} מתחיל בראש.", do=show("e-code-h1", "e-code-h2", "c5-p0", "e-var-v0")),
    P("בכל איבר כופלים את המספר בעשר, ומוסיפים את הספרה. אפס כפול עשר ועוד תשע: תשע.",
      do=hide("e-code-h1", "e-code-h2", "e-var-v0") + show("e-code-h5", "e-var-v1")),
    P("המצביע מתקדם. תשע כפול עשר ועוד תשע: תשעים ותשע.", do=hide("c5-p0", "e-var-v1") + show("c5-p1", "e-var-v2")),
    P("ושוב: תשע מאות תשעים ותשע.", do=hide("c5-p1", "e-var-v2") + show("c5-p2", "e-var-v3")),
    P("ובאיבר האחרון: תשעת אלפים תשע מאות תשעים וארבע.", do=hide("c5-p2", "e-var-v3") + show("c5-p3", "e-var-v4")),
    P(f"המצביע הגיע ל-{cc('NULL')}, והמספר נקרא כולו.", say=f"המצביע הגיע ל{NUL}, והמספר נקרא כולו.",
      do=hide("c5-p3", "e-code-h5") + show("c5-p4"), hold=0.4),
    P("ועכשיו המלכודת: למה לא ללכת עם הראש עצמו, ולחסוך משתנה?", do=show("e-t")),
    P(f"כי אחרי שמוסיפים את {cc('N')}, צריך לכתוב את הספרות החדשות לתוך הרשימה, שוב מהאיבר הראשון.",
      say="כי אחרי שמוסיפים את אֶן, צריך לכתוב את הספרות החדשות לתוך הרשימה, שוב מהאיבר הראשון."),
    P(f"מי שהתקדם עם הראש נשאר עם {cc('NULL')}, ובתוך הפונקציה כבר אין לו דרך לחזור להתחלה.",
      say=f"מי שהתקדם עם הראש נשאר עם {NUL}, ובתוך הפונקציה כבר אין לו דרך לחזור להתחלה.", hold=0.3),
    P("לכן בפתרון הרשמי הולכים עם מצביע עזר, והראש נשאר במקום.", do=show("e-ok")),
    P("את ההמשך, כתיבת הספרות והארכת הרשימה, נבנה בשלבים הבאים של הקורס.", hold=0.4),
], stage='<div class="ll-stack">' + f'<div id="e-wrap" class="h">{wc.code("e-code", READ, size=28)}</div>'
         + ll.chain("c5", D, marker="node", hidden=True) + '</div>',
   panel=f'<div class="qstem"><span class="qid">{Q["id"]}</span>מספר חיובי <code>M</code> שמור ברשימה, ספרה בכל איבר '
         'והמשמעותית בראש. כתבו פונקציה שמגדילה אותו ב-<code>N</code>.</div>'
         + ll.var("e-var", "number", [str(v) for v in N_TRACE])
         + st.card("e-c0", "ex", f"טיפוס האיבר: {cc('struct item')} מעל הפונקציה")
         + st.card("e-t", "trap", f"⚠️ הולכים עם {cc('head')}? בסוף הוא {cc('NULL')}, והתחלת הרשימה אבדה")
         + st.card("e-ok", "rule", f"🔑 מצביע עזר {cc('node')}, והראש נשאר במקום"))

recap = Scene("recap", "סיכום", [
    P(f"לסיכום: איבר הוא מבנה עם נתון ומצביע לאיבר הבא, שנכתב {cc('struct item *')}.",
      say="לסיכום: איבר הוא מבנה עם נתון ומצביע לאיבר הבא, שנכתב סְטְרַקְט אַייטֶם כוכבית.", do=show("r-1")),
    P(f"הרשימה מיוצגת על ידי הראש, והסוף מזוהה רק לפי {cc('NULL')}.",
      say=f"הרשימה מיוצגת על ידי הראש, והסוף מזוהה רק לפי {NUL}.", do=show("r-2")),
    P(f"עוברים עם מצביע עזר: מתחילים בראש, ממשיכים כל עוד הוא לא {cc('NULL')}, ומתקדמים דרך {cc('next')}.",
      say=f"עוברים עם מצביע עזר: מתחילים בראש, ממשיכים כל עוד הוא לא {NUL}, ומתקדמים דרך {NEXT}.", do=show("r-3")),
    P("ולא ניגשים לנתון של הראש לפני שבודקים שהרשימה לא ריקה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="ll-stack">' + wc.code("r-code", LOOP, size=36) + '</div>',
   panel=st.card("r-1", "rule", f"🔑 {cc('struct item *next;')}")
         + st.card("r-2", "rule", f"🔑 הסוף: {cc('next == NULL')}")
         + st.card("r-3", "rule", f"🔑 {cc('for (p = head; p; p = p->next)')}")
         + st.card("r-4", "trap", f"⚠️ {cc('head->data')} רק כש-{cc('head != NULL')}"))

VIDEO = Video("L01", "linked_lists", "איבר, ראש ומעבר ראשון", [title, idea, struct, head, loop, mx, exam, recap],
              bank={"22B-A-Q2": None})
