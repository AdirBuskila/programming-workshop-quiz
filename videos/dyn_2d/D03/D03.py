# -*- coding: utf-8 -*-
"""D03 · שחרור: שורות ואז המערך החיצוני — video script (build: tools/video/vid.py D03).

Source: courses/dyn_2d/C03.js (lesson + goal). Exam anchor: 24B-A-Q5a (p = malloc(sizeof(int*)); *p = a, a static
array; free(*p): key d, a run-time error), an MCQ that no guided quiz uses; solved in full with its trap (free only
for addresses that came from malloc/calloc/realloc), plus the side note that p's own block is never freed.
Avoided on purpose: every C03 quiz case (6 frees for 5 rows; the order task for alloc_matrix(3, 2); the 3x4
free(m)-only leak count; the loop from i = 1; free(NULL) twice). The worked example is a new 4x3 matrix: the right
order (4 rows, then the pointer array: 5 frees for 5 allocations), and the reversed order (free(m) first), whose
problem is reading m[i] from a freed block and the rows left unreachable.
Every count is computed here and checked by compiling the C with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_dyn_2d as d2
from w_code import cc

# ---------------------------------------------------------------- data (verified)
H = [[2, 9, 4], [6, 1, 7], [8, 3, 5], [0, 4, 2]]
R = len(H)
FREEM = """void free_matrix(int **m, int rows)
{
    int i;
    for (i = 0; i < rows; i++)
        free(m[i]);
    free(m);
}"""
CNT = ("static int na = 0, nf = 0;\n"
       "static void *my_calloc(size_t n, size_t s) { na++; return calloc(n, s); }\n"
       "static void my_free(void *p) { nf++; free(p); }\n#define calloc my_calloc\n#define free my_free\n")
r = wc.c_run(d2.c_main(CNT + FREEM + "\n", f'    int i, **m = (int **)calloc({R}, sizeof(int *));\n'
                       f'    for (i = 0; i < {R}; i++) m[i] = (int *)calloc(3, sizeof(int));\n'
                       f'    free_matrix(m, {R});\n    printf("%d %d", na, nf);'))
assert r is None or r == f"{R + 1} {R + 1}"
assert R + 1 == 5
WRONG = """free(m);
for (i = 0; i < 4; i++)
    free(m[i]);"""

# exam 24B-A-Q5a
Q = BANK["24B-A-Q5a"]
assert "*p = a;" in Q["question"] and "free(*p);" in Q["question"] and Q["correctId"] == "d"
OPTS = {o["id"]: o["value"] for o in Q["options"]}
assert OPTS["d"] == "שגיאת ריצה" and OPTS["c"] == "ישתחרר זיכרון בו נמצא מצביע למערך `a`"
r = wc.c_run(d2.c_main("", "    int a[5], **p = (int **)malloc(sizeof(int *));\n    *p = a;\n"
                       '    printf("%d", *p == a);\n    free(p);'))
assert r is None or r == "1"                          # *p is the static array's address (never freed by the video)
EXAM = """int a[5], **p = (int **)malloc(sizeof(int*));
*p = a;
free(*p);"""


def md(s):
    parts = s.split("`")
    return "".join(cc(x) if k % 2 else x for k, x in enumerate(parts))


FM, MM, PSAY = "פְרִי", "אֶם", "פִּי"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נשחרר מטריצה דינמית נכון: באיזה סדר, כמה פעמים, ומה קורה כשטועים.", hold=0.2),
    P("ובסוף נפתור שאלה ממבחן על שחרור של משהו שבכלל לא הוקצה.", hold=0.4),
], stage='<div class="kicker">D03 · מערכים דינמיים ודו-ממדיים</div><h1>שחרור: שורות ואז המערך החיצוני</h1>'
         '<p>לשחרר מטריצה דינמית נכון, לספור את השחרורים, ולזהות דליפות.</p>', layout="title")

rule = Scene("rule", "הכלל", [
    P(f"הכלל הבסיסי: כל הקצאה מקבלת {cc('free')} אחד בדיוק. לא פחות, ולא יותר.",
      say=f"הכלל הבסיסי: כל הקצאה מקבלת {FM} אחד בדיוק. לא פחות, ולא יותר.", do=show("u-c1")),
    P("במטריצה הזאת יש ארבע שורות, וכל אחת הוקצתה לחוד. ועוד הקצאה אחת למערך המצביעים.",
      do=show("u-m-hr0", "u-m-hr1", "u-m-hr2", "u-m-hr3", "u-m-hv")),
    P("חמש הקצאות, ולכן חמישה שחרורים. אֶר שורות, אֶר ועוד אחד שחרורים.",
      do=hide("u-m-hr0", "u-m-hr1", "u-m-hr2", "u-m-hr3", "u-m-hv") + show("u-c2"), hold=0.3),
    P(f"פונקציית {cc('free')} מקבלת כתובת שהגיעה מהקצאה, ומחזירה את כל הבלוק למערכת.",
      say=f"פונקציית {FM} מקבלת כתובת שהגיעה מהקצאה, ומחזירה את כל הבלוק למערכת."),
    P("היא לא יודעת שהבלוק מכיל מצביעים לבלוקים אחרים. היא משחררת רק אותו.", do=show("u-t"), hold=0.4),
], stage='<div class="d2-stack">' + d2.matrix("u-m", H, name="m") + '</div>',
   panel=st.card("u-c1", "rule", f"🔑 כל {cc('calloc')} ← {cc('free')} אחד")
         + st.card("u-c2", "ex", "4 שורות + מערך המצביעים = 5 שחרורים")
         + st.card("u-t", "plain", f"{cc('free(m)')} לא נכנס לתוך השורות"))

order = Scene("order", "הסדר הנכון", [
    P("הסדר הנכון: קודם השורות, אחת אחת, בלולאה.", do=show("o-code", "o-code-h4", "o-code-h5")),
    P(f"שורה אפס: {cc('free(m[0])')}. הכתובת שלה נקראת מתוך מערך המצביעים, שעדיין קיים.",
      say=f"שורה אפס: {FM} של {MM} באינדקס אפס. הכתובת שלה נקראת מתוך מערך המצביעים, שעדיין קיים.",
      do=show("o-m-hp0", "o-m-x0")),
    P("ואותו דבר לשורה אחת, שתיים ושלוש.", do=hide("o-m-hp0") + show("o-m-x1", "o-m-x2", "o-m-x3")),
    P(f"רק עכשיו, כשאף שורה כבר לא צריכה אותו, משחררים את מערך המצביעים: {cc('free(m)')}.",
      say=f"רק עכשיו, כשאף שורה כבר לא צריכה אותו, משחררים את מערך המצביעים: {FM} של {MM}.",
      do=hide("o-code-h4", "o-code-h5") + show("o-code-h6", "o-m-xo")),
    P("ספרנו: ארבעה שחרורים בלולאה ועוד אחד בסוף. חמישה, כמו מספר ההקצאות.", do=show("o-c1"), hold=0.4),
], stage='<div class="d2-stack">' + wc.code("o-code", FREEM, size=26) + d2.matrix("o-m", H, name="m", maxw=760) + '</div>',
   panel=st.card("o-c1", "rule", "🔑 קודם השורות, ורק בסוף המערך החיצוני"))

wrong = Scene("wrong", "הסדר ההפוך", [
    P("ומה אם הופכים את הסדר, ומשחררים קודם את מערך המצביעים?", do=show("w-code", "w-code-h1")),
    P("הבלוק של המצביעים חזר למערכת. אבל רק אצלו נשמרו הכתובות של השורות.", do=show("w-m-xo")),
    P(f"עכשיו הלולאה קוראת {cc('m[i]')} מתוך בלוק ששוחרר. זו קריאה מזיכרון שכבר לא שלנו: התנהגות לא מוגדרת.",
      say=f"עכשיו הלולאה קוראת {MM} באינדקס אַיי מתוך בלוק ששוחרר. זו קריאה מזיכרון שכבר לא שלנו: התנהגות לא מוגדרת.",
      do=hide("w-code-h1") + show("w-code-h3", "w-t1")),
    P("ובתוכנית נכונה אסור להסתמך עליה. ואם הכתובות אבדו, השורות נשארות בזיכרון בלי אף מצביע אליהן.",
      do=hide("w-m-a0", "w-m-a1", "w-m-a2", "w-m-a3")),
    P("זו דליפת זיכרון: ארבעה בלוקים שאי אפשר יותר לשחרר.",
      do=show("w-m-lk0", "w-m-lk1", "w-m-lk2", "w-m-lk3", "w-t2"), hold=0.3),
    P("ולכן הסדר לא עניין של סגנון. קודם מה שמוכר רק דרך המערך, ואחר כך המערך.", do=hide("w-code-h3"), hold=0.4),
], stage='<div class="d2-stack">' + wc.code("w-code", WRONG, size=28) + d2.matrix("w-m", H, name="m", maxw=760) + '</div>',
   panel=st.card("w-t1", "trap", f"⚠️ {cc('m[i]')} אחרי {cc('free(m)')}: קריאה מזיכרון משוחרר")
         + st.card("w-t2", "trap", "⚠️ שורות בלי מצביע: דליפה"))

opts = [(k, md(OPTS[k])) for k in "abcde"]
DANGLE = """free_matrix(m, 4);
m[0][0] = 5;     /* m still holds the old address */
m = NULL;"""
dangle = Scene("dangle", "אחרי השחרור", [
    P("עוד שתי הערות על פונקציית השחרור. הראשונה: למה היא צריכה לקבל את מספר השורות?", do=show("dg-c1")),
    P("כי מטריצה דינמית לא זוכרת כמה שורות יש בה. בלי הפרמטר, הלולאה לא יודעת מתי לעצור."),
    P("השנייה: אחרי השחרור, המשתנה אֶם אצל הקורא עדיין מחזיק את הכתובת הישנה. הוא לא מתאפס מעצמו.",
      do=show("dg-code", "dg-code-h1")),
    P("כתיבה דרכו היא כתיבה לזיכרון משוחרר. לפעמים זה אפילו נראה כאילו זה עובד, וזה הכי מסוכן.",
      do=hide("dg-code-h1") + show("dg-code-h2", "dg-t")),
    P("לכן נוהג טוב: מיד אחרי השחרור, שמים במצביע נָאל. ככה כל שימוש מאוחר נתפס מיד.",
      do=hide("dg-code-h2") + show("dg-code-h3", "dg-r"), hold=0.4),
], stage='<div class="d2-stack">' + wc.code("dg-code", DANGLE, size=32).replace('class="code ', 'class="code h ', 1) + '</div>',
   panel=st.card("dg-c1", "ex", f"{cc('free_matrix(m, rows)')}: מספר השורות לא שמור במטריצה")
         + st.card("dg-t", "trap", "⚠️ אחרי שחרור: המצביע עדיין מחזיק את הכתובת הישנה")
         + st.card("dg-r", "rule", f"🔑 אחרי {cc('free')}: {cc('m = NULL')}"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן. מקצים מצביע אחד למצביע, ושמים בו את הכתובת של מערך רגיל, סטטי.", do=show("e-code")),
    P(f"ואז קוראים ל-{cc('free(*p)')}. מה יקרה?", say=f"ואז קוראים ל{FM} של כוכבית {PSAY}. מה יקרה?",
      do=show("e-opts", "e-code-h3")),
    P(f"נבדוק מה זה {cc('*p')}. בשורה השנייה כתבנו לתוכו את {cc('a')}, כלומר את הכתובת של המערך הסטטי.",
      say=f"נבדוק מה זה כוכבית {PSAY}. בשורה השנייה כתבנו לתוכו את אֵי, כלומר את הכתובת של המערך הסטטי.",
      do=hide("e-code-h3") + show("e-code-h2", "e-s1")),
    P(f"אז הקריאה מבקשת לשחרר את {cc('a')}. אבל {cc('a')} לא הוקצה בהקצאה דינמית, אלא הוגדר כמשתנה רגיל.",
      say="אז הקריאה מבקשת לשחרר את אֵי. אבל אֵי לא הוקצה בהקצאה דינמית, אלא הוגדר כמשתנה רגיל.",
      do=hide("e-code-h2") + show("e-code-h3", "e-s2")),
    P(f"{cc('free')} מותרת רק על כתובת שהגיעה ממאלוק, קאלוק או ריאלוק. כאן התוצאה היא שגיאת ריצה.",
      say=f"{FM} מותרת רק על כתובת שהגיעה ממאלוק, קאלוק או ריאלוק. כאן התוצאה היא שגיאת ריצה.",
      do=show("e-ok-d"), hold=0.3),
    P("ולמה לא שאר התשובות? מערך סטטי לא משתחרר בכלל, לא כולו ולא האיבר הראשון שלו.",
      do=show("e-x-a", "e-x-b")),
    P(f"והזיכרון שבו נמצא המצביע הוא הבלוק של {cc('p')}. זה היה {cc('free(p)')}, בלי הכוכבית.",
      say=f"והזיכרון שבו נמצא המצביע הוא הבלוק של {PSAY}. זה היה {FM} של {PSAY}, בלי הכוכבית.",
      do=show("e-x-c", "e-x-e", "e-t")),
    P(f"ושימו לב: גם אם התוכנית לא הייתה קורסת, הבלוק של {cc('p')} עצמו אף פעם לא משוחרר. עוד דליפה.",
      say=f"ושימו לב: גם אם התוכנית לא הייתה קורסת, הבלוק של {PSAY} עצמו אף פעם לא משוחרר. עוד דליפה.",
      do=hide("e-code-h3"), hold=0.4),
], stage='<div class="d2-stack">' + wc.code("e-code", EXAM, size=30)
         + st.card("e-s1", "ex", f"{cc('*p')} = {cc('a')}: כתובת של מערך סטטי")
         + st.card("e-s2", "trap", f"⚠️ {cc('free')} רק על כתובת מ-{cc('malloc')}/{cc('calloc')}/{cc('realloc')}")
         + st.card("e-t", "plain", f"{cc('free(*p)')} ≠ {cc('free(p)')}") + '</div>',
   panel=f'<div class="qstem"><span class="qid">{Q["id"]}</span>מה יקרה עקב ביצוע {cc("free(*p)")}?</div>'
         + st.options("e", opts))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כל הקצאה מקבלת שחרור אחד. מטריצה עם אֶר שורות דורשת אֶר ועוד אחד שחרורים.", do=show("r-1")),
    P("קודם משחררים את השורות בלולאה, ורק אחר כך את מערך המצביעים.", do=show("r-2")),
    P("בסדר הפוך קוראים מזיכרון משוחרר, והשורות דולפות.", do=show("r-3")),
    P(f"ו-{cc('free')} רק על כתובת שהגיעה מהקצאה דינמית. נתראה בשלב הבא.",
      say=f"ו{FM} רק על כתובת שהגיעה מהקצאה דינמית. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="d2-stack">' + wc.code("r-code", FREEM, size=30) + '</div>',
   panel=st.card("r-1", "rule", "🔑 $r$ שורות → $r+1$ שחרורים")
         + st.card("r-2", "rule", f"🔑 {cc('free(m[i])')} בלולאה, ואז {cc('free(m)')}")
         + st.card("r-3", "trap", "⚠️ הפוך: קריאה מזיכרון משוחרר + דליפה")
         + st.card("r-4", "trap", f"⚠️ אין {cc('free')} למערך סטטי"))

VIDEO = Video("D03", "dyn_2d", "שחרור: שורות ואז המערך החיצוני", [title, rule, order, wrong, dangle, exam, recap],
              bank={"24B-A-Q5a": "d"})
