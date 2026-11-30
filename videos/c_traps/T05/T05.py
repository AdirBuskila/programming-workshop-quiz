# -*- coding: utf-8 -*-
"""T05 · מחרוזות ומצביעים — video script (build: tools/video/vid.py T05).

Source: courses/c_traps/C05.js (lesson + goal). Exam anchor: 20B-B-Q4c (what is "abcd" - "xyz"? key: an integer),
an MCQ no guided quiz uses. The video gives the reason the official key gives (a literal is the address of its first
character; address minus address is an integer) and adds what the standard says: the subtraction compiles, its type is
ptrdiff_t, but subtracting addresses of two different arrays is undefined, so the number itself means nothing; no
value is claimed. Options are never named by position.
Avoided on purpose: every C05 quiz case — two arrays "hi" compared with ==, "hello" + 2, s[2] = '\\0' in "hello",
strcmp("x", "x") in an if, char *s = "hi"; s[0] = 'H', and s[4] of char s[6] = "ab"; also 25B-B-Q5b (str1 == str2 on
"hello"), a twin of C05-Q1.
Worked examples: char name[] = "dan" vs char *p = "dan" (writing through the array is fine, through the pointer is
undefined: no output is claimed); word == "yes" vs strcmp(word, "yes") == 0 on char word[] = "yes";
char *s = "planet", e = s + 4: e - s is 4 and e prints "et".
Every defined value is computed here, and checked by compiling the C with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_c_traps as ct
from w_code import cc


def prog(body):
    return "#include <stdio.h>\n#include <string.h>\n#include <stddef.h>\nint main(void)\n{\n" + body + "\n    return 0;\n}\n"


# ---------------------------------------------------------------- data (verified)
r = wc.c_run(prog('    char name[] = "dan";\n    name[0] = \'D\';\n    printf("%s", name);'))
assert r is None or r == "Dan"
NAME = list("dan") + ["\\0"]
assert len(NAME) == 4

WORD = "yes"
r = wc.c_run(prog('    char word[] = "yes";\n    printf("%d", strcmp(word, "yes") == 0);'))
assert r is None or r == "1"                           # (word == "yes" compares addresses: not printed, not claimed)

PL = "planet"
K = 4
assert PL[K:] == "et"
r = wc.c_run(prog('    char *s = "planet", *e = s + 4;\n    printf("%d %s", (int)(e - s), e);'))
assert r is None or r.split() == [str(K), "et"]

# exam 20B-B-Q4c
Q = BANK["20B-B-Q4c"]
assert '"abcd" - "xyz"' in Q["question"] and Q["correctId"] == "c"
OPT = {o["id"]: o["value"] for o in Q["options"]}
assert OPT["c"] == "מספר שלם" and OPT["b"] == "כתובת" and OPT["a"] == "מחרוזת" and "בלתי חוקית" in OPT["d"]
# it compiles, and its type is ptrdiff_t (an integer type): checked with _Generic; the value is not printed
r = wc.c_run(prog('    printf("%d", _Generic("abcd" - "xyz", ptrdiff_t: 1, default: 0));'))
assert r is None or r == "1"

# ---------------------------------------------------------------- stage pieces
EX1 = """char name[] = "dan";
char *p = "dan";
name[0] = 'D';
p[0] = 'D';"""
EX2 = """char word[] = "yes";
if (word == "yes") ...
if (strcmp(word, "yes") == 0) ..."""
EX3 = """char *s = "planet";
char *e = s + 4;
printf("%d %s", (int)(e - s), e);"""
SC = "סְטְר קוֹמְפֵּר"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נבדיל בין מערך של תווים לבין מצביע למחרוזת קבועה."),
    P("נראה איך משווים מחרוזות נכון, ומה קורה כשמחסרים מחרוזת ממחרוזת, כמו בשאלה ממבחן.", hold=0.4),
], stage='<div class="kicker">T05 · מלכודות C</div><h1>מחרוזות ומצביעים</h1>'
         '<p>מערך תווים מול מצביע למחרוזת קבועה, השוואה נכונה, וכתיבה אסורה.</p>', layout="title")

arr = Scene("array", "מערך מול מצביע", [
    P("שתי השורות הראשונות נראות כמעט אותו דבר. אבל הן יוצרות דברים שונים לגמרי.", do=show("a-wrap")),
    P("הראשונה יוצרת מערך חדש, ארבעה תאים משלו, ומעתיקה לתוכו את התווים. מותר לשנות אותו.",
      do=show("a-code-h1", "a-arrw")),
    P("השנייה לא יוצרת מערך. היא יוצרת מצביע, ששומר את הכתובת של מחרוזת קבועה.",
      do=hide("a-code-h1") + show("a-code-h2", "a-lit", "a-c1")),
    P("לכתוב דרך המערך זה בסדר גמור: התא הראשון הופך לאות גדולה.",
      do=hide("a-code-h2") + show("a-code-h3", "a-arr-v0-1") + hide("a-arr-v0-0")),
    P("אבל לכתוב דרך המצביע, לתוך מחרוזת קבועה, זו התנהגות לא מוגדרת לפי התקן.",
      do=hide("a-code-h3") + show("a-code-h4", "a-t")),
    P("הקוד עובר הידור. ואז אולי התוכנית תקרוס, ואולי לא. אין שום הבטחה, ולכן אסור לסמוך על תוצאה.", hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="a-wrap" class="h">{wc.code("a-code", EX1, size=34)}</div>'
         + f'<div id="a-arrw" class="h">{ct.cells("a-arr", [["d", "D"], "a", "n", "\\0"])}</div>'
         + f'<div id="a-lit" class="h">{ct.cells("a-l", ["d", "a", "n", "\\0"], idx=False)}</div></div>',
   panel=st.card("a-c1", "ex", f"{cc('char *p = \"dan\";')} שומר רק כתובת של מחרוזת קבועה")
         + st.card("a-t", "trap", f"⚠️ {cc('p[0] = ' + chr(39) + 'D' + chr(39))}: כתיבה למחרוזת קבועה, התנהגות לא מוגדרת"))

cmp_ = Scene("compare", "השוואת מחרוזות", [
    P("עכשיו השוואה. יש לנו מערך עם המילה יֶס, ורוצים לבדוק אם זו באמת המילה יֶס.", do=show("c-wrap")),
    P("הניסיון הראשון, עם שווה שווה, לא משווה תוכן בכלל.", do=show("c-code-h2")),
    P("שם של מערך הוא הכתובת של התא הראשון שלו. ומחרוזת קבועה היא גם כתובת, של מקום אחר בזיכרון.",
      do=show("c-c1")),
    P("לכן שווה שווה בודק אם שתי הכתובות זהות. התוכן לא נבדק, ולא נקבל ממנו תשובה על המילה.", hold=0.2),
    P(f"את התוכן משווים עם {cc('strcmp')}. היא מחזירה אפס כשהמחרוזות שוות.",
      say=f"את התוכן משווים עם {SC}. היא מחזירה אפס כשהמחרוזות שוות.", do=hide("c-code-h2") + show("c-code-h3", "c-c2")),
    P("ולכן התנאי הנכון הוא: התוצאה שווה לאפס. כאן התנאי נכון.", do=hide("c-code-h3"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="c-wrap" class="h">{wc.code("c-code", EX2, size=34)}</div></div>',
   panel=st.card("c-c1", "trap", f"⚠️ {cc('==')} על מחרוזות משווה כתובות")
         + st.card("c-c2", "rule", f"🔑 שוות: {cc('strcmp(a, b) == 0')}"))

arith = Scene("arith", "חשבון כתובות", [
    P("ומה אפשר לעשות עם כתובת? חשבון. ויש שני סוגים, ששווה להפריד ביניהם.", do=show("p-wrap", "p-cells")),
    P("כתובת ועוד מספר היא כתובת. כאן אִי מצביע ארבעה תווים אחרי ההתחלה, על האות אִי.",
      do=show("p-code-h2", "p-cells-r4", "p-c1")),
    P("לכן הדפסה של אִי כמחרוזת מתחילה משם: אִי, טִי.", do=hide("p-code-h2") + show("p-code-h3", "p-out-o1")),
    P("וכתובת פחות כתובת? זו כבר לא כתובת. זה מספר שלם: כמה תאים יש ביניהן.", do=show("p-c2")),
    P("אִי פחות אֶס הוא ארבע. מספר, ולא מחרוזת ולא כתובת.", do=show("p-out-o0", "p-cells-r0")),
    P("והחיסור הזה מוגדר רק כששתי הכתובות שייכות לאותו מערך. כאן זה המצב.",
      do=hide("p-code-h3", "p-cells-r0", "p-cells-r4") + show("p-c3"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="p-wrap" class="h">{wc.code("p-code", EX3, size=32)}</div>'
         + ct.cells("p-cells", list(PL) + ["\\0"], hidden=True, small=True)
         + ct.console("p-out", ["4", " et"]) + '</div>',
   panel=st.card("p-c1", "ex", "כתובת + מספר = כתובת")
         + st.card("p-c2", "rule", "🔑 כתובת − כתובת = מספר שלם")
         + st.card("p-c3", "plain", "מוגדר רק כששתיהן באותו מערך"))

opts = [(o["id"], o["html"]) for o in Q["options"]]
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מה זה המחרוזת אֵיי בִּי סִי דִי, פחות המחרוזת אִקְס וַואי זֵד?", do=show("e-q")),
    P("כמו תמיד, מחרוזת קבועה בתוך ביטוי היא הכתובת של התו הראשון שלה.", do=show("e-c1")),
    P("אז זה כתובת פחות כתובת. אין כאן שום פעולה על הטקסט.", hold=0.2),
    P("לכן זו לא מחרוזת: חיסור לא מוחק אותיות ולא מחבר מחרוזות.", do=show("e-x-a", "e-n-a")),
    P("וזו גם לא כתובת: כתובת ועוד מספר היא כתובת, אבל כתובת פחות כתובת היא מספר.", do=show("e-x-b", "e-n-b")),
    P("והמהדר מקבל את זה: שני הצדדים הם מצביעים לתו, מאותו טיפוס. לכן זה לא בלתי חוקי.", do=show("e-x-d", "e-n-d")),
    P("התשובה: מספר שלם, ההפרש בין שתי הכתובות.", do=show("e-ok-c", "e-n-c")),
    P("ומה הערך? אין לו משמעות. שתי המחרוזות הן מערכים שונים, והמהדר מניח אותן איפה שהוא רוצה.", do=show("e-t")),
    P("לפי התקן, חיסור של כתובות משני מערכים שונים הוא בכלל התנהגות לא מוגדרת. השאלה שואלת רק מה סוג התוצאה.", hold=0.4),
], stage=f'<div class="qstem h" id="e-q"><span class="qid">{Q["id"]}</span>מהו {cc(chr(34) + "abcd" + chr(34) + " - " + chr(34) + "xyz" + chr(34))} ?</div>'
         + st.options("e", opts, notes={"a": "חיסור לא פועל על הטקסט", "b": "כתובת − כתובת אינה כתובת",
                                      "c": "ההפרש בין שתי כתובות", "d": "שני מצביעים לתו: מותר"}),
   panel=st.card("e-c1", "rule", "🔑 מחרוזת קבועה בביטוי = כתובת התו הראשון")
         + st.card("e-t", "trap", "⚠️ הערך עצמו חסר משמעות: מערכים שונים, ולפי התקן לא מוגדר"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מערך תווים הוא עותק משלכם, ומותר לשנות אותו. מצביע למחרוזת קבועה רק מצביע עליה.", do=show("r-1")),
    P("כתיבה דרך מצביע כזה היא התנהגות לא מוגדרת.", do=show("r-2")),
    P("שווה שווה על מחרוזות משווה כתובות. תוכן משווים עם סְטְר קוֹמְפֵּר, ובודקים שהתוצאה אפס.", do=show("r-3")),
    P("וכתובת פחות כתובת היא מספר שלם, ולא כתובת. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="ct-stack">' + ct.cells("r-c", list(PL) + ["\\0"], small=True) + '</div>',
   panel=st.card("r-1", "rule", f"🔑 {cc('char a[]')} עותק; {cc('char *p')} מצביע לקבוע")
         + st.card("r-2", "trap", "⚠️ כתיבה למחרוזת קבועה: התנהגות לא מוגדרת")
         + st.card("r-3", "rule", f"🔑 {cc('strcmp(a, b) == 0')}, לא {cc('a == b')}")
         + st.card("r-4", "rule", "🔑 כתובת − כתובת = מספר שלם"))

VIDEO = Video("T05", "c_traps", "מחרוזות ומצביעים", [title, arr, cmp_, arith, exam, recap], bank={"20B-B-Q4c": "c"})
