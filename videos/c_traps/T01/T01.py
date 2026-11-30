# -*- coding: utf-8 -*-
"""T01 · תווים הם מספרים — video script (build: tools/video/vid.py T01).

Source: courses/c_traps/C01.js (lesson + goal). Exam anchor: 20B-A-Q5 (bonus output question: the array "C++" becomes
"C--" through character arithmetic '+'-'+' and '-'-'+'), an open question (bank key None) that no guided quiz uses.
It is a pure char trap: every step is "a character is its ASCII code". Not a twin of the boss item 25B-B-Q6 (division
of '/' by itself, a loop that stops at 0) or of any C01 quiz item.
Avoided on purpose: every C01 quiz case — printf("%d", '0') (its code is never printed or said), '7' - '0', the %c
line 'a'+1 / 'A'+2 / '0'+3, the "which does not print 0" list, and 'x' - 'a' + 'A'. The rule "'0' is not 0, only
'\\0' is" is taught as the lesson's rule, without computing any of those items.
Worked examples: printf("%d %c", 'C', 'C' + 2) -> "67 E"; the digit '9' printed with %d (57) and '9' - '0' (9).
Every printed value is computed here, and checked by compiling the C with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_c_traps as ct
from w_code import cc

# ---------------------------------------------------------------- data (verified)
def prog(body):
    return "#include <stdio.h>\nint main(void)\n{\n" + body + "\n    return 0;\n}\n"


assert (ord("C"), ord("C") + 2, chr(ord("C") + 2)) == (67, 69, "E")
OUT1 = f"{ord('C')} {chr(ord('C') + 2)}"
assert OUT1 == "67 E"
r = wc.c_run(prog('    printf("%d %c", \'C\', \'C\' + 2);'))
assert r is None or r == OUT1
r = wc.c_run(prog('    printf("%c", 67);'))
assert r is None or r == "C"

assert ord("9") == 57 and ord("9") - ord("0") == 9
assert all(ord(str(k)) - ord("0") == k for k in range(10))          # the digits are consecutive
OUT2 = ["57", "9"]
r = wc.c_run(prog("    char d = '9';\n    printf(\"%d \", d);\n    printf(\"%d\", d - '0');"))
assert r is None or r.split() == OUT2
r = wc.c_run(prog("    printf(\"%d\", '\\0');"))
assert r is None or r == "0"

# exam 20B-A-Q5
Q = BANK["20B-A-Q5"]
assert "correctId" not in Q and "C[c]+=!c?'+'-'+':'-'-'+';" in Q["question"] and 'char C[]="C++", c;' in Q["question"]
assert "C--" in Q["solution"]
PLUS, MINUS = ord("+"), ord("-")
assert (PLUS, MINUS, PLUS - PLUS, MINUS - PLUS) == (43, 45, 0, 2)
arr = [ord(ch) for ch in "C++"]
ADDS = []
for c in range(3):
    add = (PLUS - PLUS) if not c else (MINUS - PLUS)     # += binds weaker than ?:, so the whole ?: is added
    ADDS.append(add)
    arr[c] += add
assert ADDS == [0, 2, 2] and "".join(map(chr, arr)) == "C--"
r = wc.c_run(prog('    char C[]="C++", c;\n    for (c=0; c<3; c++)\n        C[c]+=!c?\'+\'-\'+\':\'-\'-\'+\';\n    puts(C);'))
assert r is None or r == "C--"

# ---------------------------------------------------------------- stage pieces
EX1 = """printf("%d %c", 'C', 'C' + 2);"""
EX2 = """char d = '9';
printf("%d ", d);
printf("%d", d - '0');"""
EXAM = """void main()
{
  char C[]="C++", c;
  for (c=0; c<3; c++)
       C[c]+=!c?'+'-'+':'-'-'+';
  puts(C);
}"""

PF, PD, PC = "פְּרִינְט אֶף", "אחוז דִי", "אחוז סִי"
DIG = [str(k) for k in range(10)]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נראה שבשפת סי, תו הוא בעצם מספר שלם קטן."),
    P("נחשב מה מדפיסה פקודת הדפסה כשמעבירים לה תו, ונפתור שאלת בונוס אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">T01 · מלכודות C</div><h1>תווים הם מספרים</h1>'
         '<p>לחשב מה מדפיסה printf כשמעבירים לה תו, ולהבדיל בין התו \'0\' לבין המספר 0.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("בזיכרון של המחשב אין אותיות. יש רק מספרים.", do=show("i-cells")),
    P(f"לכן תו בגרשיים בודדים, כמו {cc(chr(39) + 'A' + chr(39))}, הוא מספר שלם: הקוד שלו בטבלת אסקי.",
      say="לכן תו בגרשיים בודדים, כמו האות אֵיי, הוא מספר שלם: הקוד שלו בטבלת אַסְקִי."),
    P("הקוד של אֵיי גדולה הוא שישים וחמש, של בִּי שישים ושש, ושל סִי שישים ושבע.",
      do=show("i-k0", "i-k1", "i-k2")),
    P("האותיות רצופות בטבלה, ולכן כל אות גדולה באחת מהאות שלפניה.", do=show("i-c1")),
    P("גם הספרות רצופות: תו הספרה שבע בא מיד אחרי תו הספרה שש.", do=show("i-dg", "i-c2")),
    P("ואותיות קטנות הן רצף אחר, רחוק יותר: אֵיי קטנה היא תשעים ושבע.", do=show("i-c3"), hold=0.3),
    P(f"מכאן הכלל: על תו אפשר לחבר, לחסר ולהשוות, בדיוק כמו על מספר. {cc(chr(39) + 'A' + chr(39) + ' + 1')} הוא {cc(chr(39) + 'B' + chr(39))}.",
      say="מכאן הכלל: על תו אפשר לחבר, לחסר ולהשוות, בדיוק כמו על מספר. אֵיי ועוד אחת הוא בִּי.",
      do=show("i-r"), hold=0.4),
], stage='<div class="ct-stack">'
         + f'<div id="i-cells" class="h">{ct.cells("i", ["A", "B", "C"], codes=["65", "66", "67"], idx=False)}</div>'
         + f'<div id="i-dg" class="h">{ct.cells("j", ["5", "6", "7"], idx=False)}</div></div>',
   panel=st.card("i-c1", "plain", "אותיות גדולות: רצף אחד")
         + st.card("i-c2", "plain", "ספרות: רצף שני")
         + st.card("i-c3", "plain", f"אותיות קטנות: רצף שלישי, {cc(chr(39) + 'a' + chr(39))} הוא 97")
         + st.card("i-r", "rule", "🔑 תו הוא מספר שלם: הקוד שלו. אפשר לחשב איתו"))

ex1 = Scene("print", "תו בהדפסה", [
    P("אז מה קובע אם על המסך יופיע מספר או אות? התבנית בהדפסה.", do=show("p-wrap")),
    P(f"התבנית {cc('%d')} מדפיסה את המספר כמו שהוא.", say=f"התבנית {PD} מדפיסה את המספר כמו שהוא.", do=show("p-c1")),
    P(f"והתבנית {cc('%c')} מדפיסה את התו שהמספר הוא הקוד שלו.", say=f"והתבנית {PC} מדפיסה את התו שהמספר הוא הקוד שלו.",
      do=show("p-c2")),
    P("נעבור על השורה. הערך הראשון הוא התו סִי, כלומר שישים ושבע.", do=show("p-s-s0")),
    P(f"הוא הולך לתבנית {cc('%d')}, ולכן מודפס המספר שישים ושבע, ולא האות.",
      say=f"הוא הולך לתבנית {PD}, ולכן מודפס המספר שישים ושבע, ולא האות.", do=show("p-out-o0")),
    P("הערך השני: סִי ועוד שתיים, כלומר שישים ושבע ועוד שתיים, שזה שישים ותשע.", do=show("p-s-s1")),
    P(f"הוא הולך לתבנית {cc('%c')}. שישים ותשע הוא הקוד של האות אִי.",
      say=f"הוא הולך לתבנית {PC}. שישים ותשע הוא הקוד של האות אִי.", do=show("p-s-s2", "p-out-o1")),
    P("והרווח שבין התבניות מודפס כמו שהוא. הפלט: שישים ושבע, רווח, אִי.", hold=0.3),
    P(f"ובכיוון ההפוך: {cc('printf(\"%c\", 67)')} מדפיס את האות סִי. אותו מספר, תבנית אחרת.",
      say=f"ובכיוון ההפוך: {PF} עם {PC} ושישים ושבע מדפיס את האות סִי. אותו מספר, תבנית אחרת.", do=show("p-c3"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="p-wrap" class="h">{wc.code("p-code", EX1, size=36)}</div>'
         + ct.steps("p-s", ["'C'      ->  67            ->  %d  ->  67",
                            "'C' + 2  ->  67 + 2 = 69",
                            "69                        ->  %c  ->  E"], size=30)
         + ct.console("p-out", ["67", " E"]) + '</div>',
   panel=st.card("p-c1", "ex", f"{cc('%d')}: מדפיסה את המספר")
         + st.card("p-c2", "ex", f"{cc('%c')}: מדפיסה את התו שזה הקוד שלו")
         + st.card("p-c3", "rule", f"🔑 {cc('printf(\"%c\", 67)')} מדפיס {cc('C')}"))

ex2 = Scene("digits", "ספרה מול ערכה", [
    P("עכשיו הספרות. כאן מגיעה המלכודת הכי נפוצה.", do=show("d-wrap")),
    P(f"המשתנה {cc('d')} מקבל את התו תשע. מה יש בו באמת? הקוד של התו, ולא המספר תשע.",
      say="המשתנה דִי מקבל את התו תשע. מה יש בו באמת? הקוד של התו, ולא המספר תשע.", do=show("d-code-h1")),
    P(f"ולכן ההדפסה הראשונה, עם {cc('%d')}, מדפיסה חמישים ושבע.",
      say=f"ולכן ההדפסה הראשונה, עם {PD}, מדפיסה חמישים ושבע.", do=hide("d-code-h1") + show("d-code-h2", "d-out-o0", "d-cells-k9")),
    P("ואיך מקבלים מהתו את הערך של הספרה? משתמשים בזה שהספרות רצופות.", do=hide("d-code-h2") + show("d-cells")),
    P("תו הספרה אפס בא ראשון, ואחריו כל ספרה במקום של הערך שלה.", do=show("d-cells-r0", "d-cells-r9")),
    P("לכן המרחק מתו האפס עד תו התשע הוא בדיוק תשעה מקומות.", hold=0.2),
    P(f"וזה החישוב {cc(chr(39) + '9' + chr(39) + ' - ' + chr(39) + '0' + chr(39))}: ההדפסה השנייה מדפיסה תשע.",
      say="וזה החישוב: התו תשע פחות התו אפס. ההדפסה השנייה מדפיסה תשע.",
      do=show("d-code-h3", "d-out-o1", "d-c1")),
    P("את הקוד של תו האפס לא צריך לזכור בשביל זה. מספיק שהספרות רצופות.", do=hide("d-cells-r0", "d-cells-r9", "d-code-h3")),
    P(f"ומכאן המלכודת: התו אפס, {cc(chr(39) + '0' + chr(39))}, אינו המספר אפס. זה סימן שמופיע על המסך, ויש לו קוד משלו.",
      say="ומכאן המלכודת: התו אפס, בגרשיים, אינו המספר אפס. זה סימן שמופיע על המסך, ויש לו קוד משלו.",
      do=show("d-t1")),
    P(f"התו היחיד ששווה אפס הוא תו הסיום {cc(chr(39) + chr(92) + '0' + chr(39))}, לוכסן הפוך ואפס.",
      say="התו היחיד ששווה אפס הוא תו הסיום: לוכסן הפוך ואפס, בגרשיים.", do=show("d-t2")),
    P(f"ובמרכאות כפולות, {cc(chr(34) + '0' + chr(34))} היא בכלל מחרוזת, ולא תו.",
      say="ובמרכאות כפולות, אפס היא בכלל מחרוזת, ולא תו.", do=show("d-t3"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="d-wrap" class="h">{wc.code("d-code", EX2, size=34)}</div>'
         + ct.cells("d-cells", DIG, codes=[""] * 9 + ["57"], hidden=True, size=30, small=True)
         + ct.console("d-out", ["57", " 9"]) + '</div>',
   panel=st.card("d-c1", "rule", f"🔑 {cc('d - ' + chr(39) + '0' + chr(39))}: הערך של תו ספרה")
         + st.card("d-t1", "trap", f"⚠️ {cc(chr(39) + '0' + chr(39))} הוא סימן עם קוד משלו, לא 0")
         + st.card("d-t2", "rule", f"🔑 רק {cc(chr(39) + chr(92) + '0' + chr(39))} שווה 0")
         + st.card("d-t3", "trap", f"⚠️ {cc(chr(34) + '0' + chr(34))} היא מחרוזת, {cc(chr(39) + '0' + chr(39))} הוא תו"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלת בונוס ממבחן: מה מדפיסה התוכנית הזאת? ובמבחן חובה גם לנמק.", do=show("e-wrap")),
    P("המערך סִי גדולה מאותחל במחרוזת: סִי, פלוס, פלוס, ותו סיום.", do=show("e-code-h3", "e-arr")),
    P("והמשתנה סִי קטנה הוא האינדקס. הוא מוגדר כתו, אבל כבר ראינו שתו הוא מספר. הוא רץ מאפס עד שתיים.",
      do=hide("e-code-h3") + show("e-code-h4")),
    P("השורה המעניינת היא השורה שבתוך הלולאה. קודם כול, מה מתבצע קודם?", do=hide("e-code-h4") + show("e-code-h5")),
    P("הפעולה פלוס שווה חלשה מאוד. לכן כל הביטוי עם סימן השאלה והנקודתיים מחושב קודם, ורק אז מתווסף לתא.",
      do=show("e-s-s0")),
    P("סימן קריאה הוא שלילה: אם האינדקס אפס, התנאי נכון ולוקחים את מה שלפני הנקודתיים.", do=show("e-c1")),
    P("באיבר הראשון האינדקס אפס. מחשבים פלוס פחות פלוס: קוד פחות אותו קוד, כלומר אפס.", do=show("e-s-s1", "e-arr-r0")),
    P("מוסיפים אפס, והתו סִי נשאר כמו שהוא.", do=hide("e-arr-r0")),
    P("באינדקס אחת התנאי לא נכון, ולוקחים את מה שאחרי הנקודתיים: מינוס פחות פלוס.", do=show("e-arr-r1")),
    P("הקוד של פלוס הוא ארבעים ושלוש, והקוד של מינוס ארבעים וחמש. ההפרש הוא שתיים.",
      do=show("e-s-s2", "e-arr-k1", "e-arr-k2")),
    P("מוסיפים שתיים לתו פלוס: ארבעים ושלוש ועוד שתיים הוא ארבעים וחמש, וזה התו מינוס.",
      do=show("e-s-s3") + hide("e-arr-v1-0", "e-arr-k1") + show("e-arr-v1-1")),
    P("באינדקס שתיים קורה בדיוק אותו דבר: גם הוא הופך למינוס.",
      do=hide("e-arr-r1", "e-arr-v2-0", "e-arr-k2") + show("e-arr-r2", "e-arr-v2-1")),
    P("עכשיו האינדקס שלוש, והלולאה נגמרת. ההדפסה מדפיסה את המחרוזת עד תו הסיום.", do=hide("e-arr-r2", "e-code-h5") + show("e-code-h6")),
    P("הפלט: סִי, מינוס, מינוס.", do=show("e-out-o0"), hold=0.3),
    P("והמלכודת: מי שקורא את הסימנים כפעולות של פלוס ומינוס, במקום כקודים של תווים, הולך לאיבוד.", do=show("e-t")),
    P("ובנימוק כותבים בדיוק את החשבון: פלוס פחות פלוס הוא אפס, ומינוס פחות פלוס הוא שתיים.", do=show("e-ok"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="e-wrap" class="h">{wc.code("e-code", EXAM, size=27)}</div>'
         + ct.cells("e-arr", ["C", ["+", "-"], ["+", "-"], "\\0"], codes=["67", "43", "43", "0"], hidden=True, size=32)
         + ct.console("e-out", ["C--"]) + '</div>',
   panel=f'<div class="qstem"><span class="qid">{Q["id"]}</span>מהו הפלט של התוכנית? חובה לנמק.</div>'
         + ct.steps("e-s", ["C[c] += (!c ? ('+'-'+') : ('-'-'+'));",
                            "c == 0:  '+' - '+'  =  0",
                            "c >= 1:  '-' - '+'  =  45 - 43  =  2",
                            "'+' + 2  =  43 + 2  =  45  =  '-'"], size=24)
         + st.card("e-c1", "ex", f"{cc('!c')} נכון רק כש-{cc('c == 0')}")
         + st.card("e-t", "trap", "⚠️ הסימנים בגרשיים הם קודים של תווים, לא פעולות")
         + st.card("e-ok", "rule", f"🔑 {cc(chr(39) + '-' + chr(39) + ' - ' + chr(39) + '+' + chr(39))} הוא 2, ולכן {cc(chr(39) + '+' + chr(39))} הופך ל-{cc(chr(39) + '-' + chr(39))}"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: תו בגרשיים הוא מספר שלם, הקוד שלו בטבלת אַסְקִי, ואפשר לחשב איתו.", do=show("r-1")),
    P(f"התבנית {cc('%d')} מדפיסה את הקוד, והתבנית {cc('%c')} מדפיסה את התו.",
      say=f"התבנית {PD} מדפיסה את הקוד, והתבנית {PC} מדפיסה את התו.", do=show("r-2")),
    P("הספרות רצופות, ולכן תו ספרה פחות התו אפס נותן את הערך שלה.", do=show("r-3")),
    P("והתו אפס אינו המספר אפס: רק תו הסיום שווה אפס. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="ct-stack">' + ct.cells("r-c", ["A", "B", "C"], codes=["65", "66", "67"], idx=False) + '</div>',
   panel=st.card("r-1", "rule", "🔑 תו = קוד אסקי, מספר שלם")
         + st.card("r-2", "rule", f"🔑 {cc('%d')} קוד, {cc('%c')} תו")
         + st.card("r-3", "rule", f"🔑 {cc('c - ' + chr(39) + '0' + chr(39))} הוא ערך הספרה")
         + st.card("r-4", "trap", f"⚠️ {cc(chr(39) + '0' + chr(39))} ≠ 0, רק {cc(chr(39) + chr(92) + '0' + chr(39))} שווה 0"))

VIDEO = Video("T01", "c_traps", "תווים הם מספרים", [title, idea, ex1, ex2, exam, recap], bank={"20B-A-Q5": None})
