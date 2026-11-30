# -*- coding: utf-8 -*-
"""T03 · קדימויות והשמה — video script (build: tools/video/vid.py T03).

Source: courses/c_traps/C03.js (lesson + goal). Exam anchor: 22B-B-Q5 (bonus output question:
strcmp("&","&&") & strcmp("&","&&") | ("strcmp(&,&&)" && "strcmp(&,&&)") printed with %d), an open question
(bank key None) that no guided quiz uses. It is exactly this level's topic: & vs &&, the precedence of & over |,
and a string literal as a (non-NULL) address in a logical test. The plan listed it for T09; it moved here because the
plan's T03 candidate 23B-B-Q5a ("which printf does not print 0": '0', '\\0', NULL, EOF+1) is a content twin of
C01-Q4 ('\\0', '0', '0'-'0', 'a'-'a': the same answer, '0') and belongs to the character topic anyway.
The video states what the standard guarantees: strcmp only promises a negative value; the official key assumes -1
(the course's compiler); in general s & s | 1 is s with its lowest bit set, so the result is negative and odd.
Avoided on purpose: every C03 quiz case — if (x = 0) with x = 5, 4 & 3 == 3, 3 ^ 2 and 1 << 4, i++ && j++,
5 > 3 > 1, 2 + 3 * 4 % 5.
Worked examples: if (n = 3) with n = 7 (prints "yes 3"); 6 & 1, 6 && 1, 6 | 1, 6 || 1.
Every printed value is computed here, and checked by compiling the C with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_c_traps as ct
from w_code import cc


def prog(body, inc=""):
    return "#include <stdio.h>\n" + inc + "int main(void)\n{\n" + body + "\n    return 0;\n}\n"


# ---------------------------------------------------------------- data (verified)
EX1 = """int n = 7;
if (n = 3)
    printf("yes ");
printf("%d", n);"""
n = 3                                       # the assignment's value is 3: true
OUT1 = (["yes"] if n else []) + [str(n)]
assert OUT1 == ["yes", "3"]
r = wc.c_run(prog(EX1))
assert r is None or r.split() == OUT1

A, B = 6, 1
BITS = (A & B, int(bool(A) and bool(B)), A | B, int(bool(A) or bool(B)))
assert BITS == (0, 1, 7, 1) and format(A, "03b") == "110" and format(B, "03b") == "001"
r = wc.c_run(prog('    int a = 6, b = 1;\n    printf("%d %d %d %d", a & b, a && b, a | b, a || b);'))
assert r is None or r.split() == [str(v) for v in BITS]

# exam 22B-B-Q5
Q = BANK["22B-B-Q5"]
EXPR = 'strcmp("&","&&")&strcmp("&","&&")|("strcmp(&,&&)"&&"strcmp(&,&&)")'
assert "correctId" not in Q and EXPR in Q["question"] and "-1" in Q["solution"]
assert "&" < "&&"                                           # a proper prefix comes first: strcmp is negative
S_OFF = -1                                                  # the official key's value of strcmp("&","&&")
LOGIC = 1                                                   # two non-NULL addresses: && gives 1
assert (S_OFF & S_OFF) == -1 and ((S_OFF & S_OFF) | LOGIC) == -1
assert all(((s & s) | 1) < 0 and ((s & s) | 1) % 2 == 1 for s in range(-300, 0))   # any negative s: negative, odd
assert ((-38 & -38) | 1) == -37
r = wc.c_run(prog('    int s = strcmp("&","&&");\n    printf("%d %d", s, ' + EXPR + ');', "#include <string.h>\n"))
if r is not None:
    s_here, out_here = map(int, r.split())
    assert s_here < 0 and out_here == ((s_here & s_here) | 1)

# ---------------------------------------------------------------- stage pieces
EXAM = """printf("%d",
   strcmp("&","&&") & strcmp("&","&&")
 | ("strcmp(&,&&)" && "strcmp(&,&&)"));"""
SC, AMP, AND, OR, PIPE = "סְטְר קוֹמְפֵּר", "אמפרסנד", "וגם", "או", "קו אנכי"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נראה למה השמה בתוך תנאי היא מלכודת, ומה ההבדל בין פעולות על סיביות לפעולות לוגיות."),
    P("ונפתור שאלת בונוס ממבחן שכולה סדר חישוב.", hold=0.4),
], stage='<div class="kicker">T03 · מלכודות C</div><h1>קדימויות והשמה</h1>'
         '<p>להבחין בין = ל-==, בין פעולות סיביות ללוגיות, ולחשב ביטויים שבהם סדר החישוב מפתיע.</p>', layout="title")

assign = Scene("assign", "השמה בתוך תנאי", [
    P("סימן שווה אחד הוא השמה. שני סימני שווה הם השוואה. בתוך תנאי קל מאוד להתבלבל.", do=show("a-wrap")),
    P("כאן המשתנה אֶן מתחיל בשבע. והתנאי כתוב עם שווה אחד בלבד.", do=show("a-code-h1", "a-var-v0")),
    P("זו לא בדיקה. זו השמה: אֶן מקבל שלוש.", do=hide("a-code-h1", "a-var-v0") + show("a-code-h2", "a-var-v1")),
    P("ולהשמה יש ערך: הערך שהושם, כלומר שלוש. שלוש שונה מאפס, ולכן התנאי נכון.", do=show("a-c1")),
    P("מודפס יֶס, ואחריו הערך החדש של אֶן: שלוש. השבע אבד.", do=hide("a-code-h2") + show("a-code-h4", "a-out-o0", "a-out-o1")),
    P("והקוד עובר הידור בלי שגיאה. לכן זו מלכודת: אין שום התרעה.", do=show("a-t"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="a-wrap" class="h">{wc.code("a-code", EX1, size=36)}</div>'
         + ct.var("a-var", "n", ["7", "3"]) + ct.console("a-out", ["yes", " 3"]) + '</div>',
   panel=st.card("a-c1", "rule", f"🔑 הערך של {cc('n = 3')} הוא 3, כלומר אמת")
         + st.card("a-t", "trap", f"⚠️ {cc('if (n = 3)')} משנה את {cc('n')} ותמיד נכון"))

bits = Scene("bits", "סיביות מול לוגיקה", [
    P(f"עכשיו שני אופרטורים שנראים דומים: {cc('&')} אחד, ו-{cc('&&')} כפול.",
      say=f"עכשיו שני אופרטורים שנראים דומים: {AMP} אחד, ו{AMP} כפול."),
    P(f"{cc('&&')} הוא וגם לוגי. הוא שואל רק אם כל צד שונה מאפס, ותמיד נותן אפס או אחת.",
      say=f"{AMP} כפול הוא וגם לוגי. הוא שואל רק אם כל צד שונה מאפס, ותמיד נותן אפס או אחת.", do=show("b-c1")),
    P(f"{cc('&')} אחד עובד על כל סיבית בנפרד: סיבית בתוצאה דולקת רק אם היא דולקת בשני הצדדים.",
      say=f"{AMP} אחד עובד על כל סיבית בנפרד: סיבית בתוצאה דולקת רק אם היא דולקת בשני הצדדים.", do=show("b-c2")),
    P("ניקח שש ואחת. בבינארי, שש הוא אחת אחת אפס, ואחת הוא אפס אפס אחת.", do=show("b-s-s0", "b-s-s1")),
    P("אין אף סיבית שדולקת בשניהם. לכן שש אמפרסנד אחת הוא אפס.", do=show("b-s-s2")),
    P("אבל שני הצדדים שונים מאפס, ולכן שש וגם אחת הוא אחת. אותם מספרים, תוצאה הפוכה.", do=show("b-s-s3")),
    P(f"וכך גם עם או: {cc('|')} על סיביות נותן שבע, ו-{cc('||')} לוגי נותן אחת.",
      say=f"וכך גם עם או: {PIPE} אחד על סיביות נותן שבע, ושני קווים, או לוגי, נותן אחת.", do=show("b-s-s4", "b-s-s5")),
    P("ועוד דבר שחשוב לשאלה: מי חזק ממי? אמפרסנד חזק מהקו האנכי, ושניהם חזקים מהאופרטורים הלוגיים.", do=show("b-c3")),
    P("והשוואות, כמו שווה שווה, חזקות מכולם. בספק, שמים סוגריים.", hold=0.4),
], stage='<div class="ct-stack">' + ct.steps("b-s", ["6       =  110",
                                                    "1       =  001",
                                                    "6 &  1  =  000  =  0",
                                                    "6 && 1  =  1",
                                                    "6 |  1  =  111  =  7",
                                                    "6 || 1  =  1"], size=36) + '</div>',
   panel=st.card("b-c1", "ex", f"{cc('&&')} {cc('||')}: לוגי, התוצאה 0 או 1")
         + st.card("b-c2", "ex", f"{cc('&')} {cc('|')}: סיבית מול סיבית")
         + st.card("b-c3", "rule", f"🔑 מהחזק לחלש: {cc('==')}, {cc('&')}, {cc('|')}, {cc('&&')}, {cc('||')}, {cc('=')}"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלת בונוס ממבחן: מה מדפיסה הפקודה הזאת? פרשנו אותה על כמה שורות, כדי שיהיה נוח לקרוא.", do=show("e-wrap")),
    P("צעד ראשון: איך הביטוי מתחלק. אמפרסנד חזק מהקו האנכי, ולכן הוא מחושב קודם.", do=show("e-s-s0")),
    P("משמאל לקו: אותה השוואת מחרוזות פעמיים, עם אמפרסנד ביניהן. מימין: הסוגריים.", do=show("e-code-h2")),
    P(f"נתחיל משמאל. {cc('strcmp')} משווה את המחרוזת עם אמפרסנד אחד למחרוזת עם שניים.",
      say=f"נתחיל משמאל. {SC} משווה את המחרוזת עם אמפרסנד אחד למחרוזת עם שניים."),
    P("הראשונה היא התחלה של השנייה, ולכן היא קודמת לה. התוצאה שלילית, ובפתרון הרשמי מינוס אחת.", do=show("e-s-s1")),
    P("מינוס אחת אמפרסנד מינוס אחת: כל סיבית עם עצמה נשארת כמו שהיא. התוצאה מינוס אחת.", do=show("e-s-s2")),
    P("עכשיו הסוגריים. זה לא קריאה לפונקציה! אלה שתי מחרוזות קבועות, בתוך מרכאות.",
      do=hide("e-code-h2") + show("e-code-h3", "e-t1")),
    P("מחרוזת קבועה היא כתובת, וכתובת שלה אף פעם אינה אפס. שני צדדים שונים מאפס, וגם לוגי נותן אחת.",
      do=show("e-s-s3")),
    P("ונשאר מינוס אחת, קו אנכי, אחת. במינוס אחת כל הסיביות דולקות.", do=hide("e-code-h3") + show("e-s-s4")),
    P("או על סיביות לא מכבה אף סיבית, ולכן התוצאה עדיין מינוס אחת. זה מה שמודפס.", do=show("e-out-o0"), hold=0.3),
    P("והמלכודת: מי שמבלבל בין אמפרסנד אחד לכפול, יחשב כאן אחת במקום מינוס אחת.", do=show("e-t2")),
    P("הערה: התקן מבטיח רק שהתוצאה של השוואת המחרוזות שלילית. הפתרון הרשמי מניח מינוס אחת.", do=show("e-n")),
    P("עם ערך שלילי אחר, הביטוי היה נותן את אותו מספר עם הסיבית האחרונה דולקת: תמיד שלילי ואי זוגי.", hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="e-wrap" class="h">{wc.code("e-code", EXAM, size=27)}</div>'
         + ct.steps("e-s", ["( s & s ) | ( lit && lit )",
                            "s = strcmp(\"&\",\"&&\")  <  0    (key: -1)",
                            "-1 & -1  =  -1",
                            "\"...\" && \"...\"  =  1",
                            "-1 | 1  =  ...111 | ...001  =  -1"], size=26)
         + ct.console("e-out", ["-1"]) + '</div>',
   panel=f'<div class="qstem"><span class="qid">{Q["id"]}</span>מהו הפלט של התוכנית? נמקו.</div>'
         + st.card("e-t1", "ex", "מחרוזת קבועה היא כתובת, שונה מ-NULL")
         + st.card("e-t2", "trap", f"⚠️ {cc('&')} אינו {cc('&&')}: {cc('-1 & -1')} הוא -1, לא 1")
         + st.card("e-n", "plain", f"התקן: {cc('strcmp')} רק שלילית. עם {cc('s')} שלילי כלשהו: {cc('s | 1')}, אי-זוגי ושלילי"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: שווה אחד בתוך תנאי הוא השמה. הוא משנה את המשתנה, והערך שלו הוא הערך שהושם.", do=show("r-1")),
    P("אמפרסנד אחד וקו אחד פועלים על סיביות. כפולים, הם לוגיים ונותנים רק אפס או אחת.", do=show("r-2")),
    P("השוואה חזקה מאמפרסנד, אמפרסנד חזק מקו אנכי, ושניהם חזקים מהלוגיים.", do=show("r-3")),
    P("ומחרוזת קבועה בתוך תנאי היא כתובת, ולכן היא תמיד אמת. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="ct-stack">' + ct.steps("r-s", ["6 &  1  =  0", "6 && 1  =  1", "if (n = 3)  ->  n == 3, true"],
                                            size=36, hidden_all=False) + '</div>',
   panel=st.card("r-1", "trap", f"⚠️ {cc('=')} בתנאי הוא השמה")
         + st.card("r-2", "rule", f"🔑 {cc('&')} {cc('|')} סיביות; {cc('&&')} {cc('||')} לוגי")
         + st.card("r-3", "rule", f"🔑 {cc('==')} ← {cc('&')} ← {cc('|')} ← {cc('&&')} ← {cc('||')}")
         + st.card("r-4", "rule", "🔑 מחרוזת קבועה בתנאי: כתובת, אמת"))

VIDEO = Video("T03", "c_traps", "קדימויות והשמה", [title, assign, bits, exam, recap], bank={"22B-B-Q5": None})
