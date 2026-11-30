# -*- coding: utf-8 -*-
"""T09 · אתגר המלכודות — boss walkthrough (build: tools/video/vid.py T09).

Source: courses/c_traps/C09.js (boss: 19S-A-Q4d, 20B-A-Q4a, 19B-A-Q5, 25B-A-Q6, 25B-B-Q6 — none of them is solved or
hinted at here). Walkthrough of three exam questions no quiz uses:
  21B-B-Q5  printf("%d",printf("%d%d",printf("%d",11),printf("%d",11)))  -> 1111222 (printf returns the number of
            characters it printed; the two inner calls may run in either order, but they are identical)
  23B-A-Q6  puts("puts"-strlen("strlen")+sizeof"sizeof")  -> uts (strlen 6, sizeof 7, the literal is an address)
The video says that, by the letter of the standard, the intermediate address "puts" - 6 lies before the array (undefined
behavior); the official answer, and every real compiler, take the net shift +1.
The plan's third candidate 19S-A-Q5 is not used: its key holds only with 32-bit addresses (on 64 bits the square of the
address overflows long long and the program crashes). 22B-B-Q5, also in the plan, is solved in T03.
23B-A-Q6 shows sizeof"sizeof" = 7; the boss item 19B-A-Q5 is about sizeof"sizeof"[i] (the size of one character), and
the video never indexes the literal or discusses that precedence.
  21B-B-Q4a (MCQ, key d) a static local x in f hiding the global x -> 010112 (both start at 0; static keeps its
            value). Shown with its five output options; the two prose options are left out for space.
Every printed value is computed here, and checked by compiling the C with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_c_traps as ct
from w_code import cc


def prog(body):
    return "#include <stdio.h>\n#include <string.h>\nint main(void)\n{\n" + body + "\n    return 0;\n}\n"


# ---------------------------------------------------------------- data (verified)
Q1 = BANK["21B-B-Q5"]
assert "correctId" not in Q1 and 'printf("%d",printf("%d%d",printf("%d",11),printf("%d",11)))' in Q1["question"]
inner = "%d" % 11
n_inner = len(inner)
mid = "%d%d" % (n_inner, n_inner)
n_mid = len(mid)
outer = "%d" % n_mid
OUT1 = inner + inner + mid + outer
assert (inner, n_inner, mid, n_mid, outer, OUT1) == ("11", 2, "22", 2, "2", "1111222")
assert OUT1 in Q1["solution"]
r = wc.c_run(prog('    printf("%d",printf("%d%d",printf("%d",11),printf("%d",11)));'))
assert r is None or r == OUT1

Q2 = BANK["23B-A-Q6"]
assert "correctId" not in Q2 and 'puts("puts"-strlen("strlen")+sizeof"sizeof");' in Q2["question"]
L, S = len("strlen"), len("sizeof") + 1
SHIFT = -L + S
assert (L, S, SHIFT) == (6, 7, 1) and "puts"[SHIFT:] == "uts" and "uts" in Q2["solution"]
r = wc.c_run(prog('    puts("puts"-strlen("strlen")+sizeof"sizeof");'))
assert r is None or r == "uts"

Q3 = BANK["21B-B-Q4a"]
assert Q3["correctId"] == "d" and "static int x;" in Q3["question"]
SX, GX, OUT3 = 0, 0, ""                              # static x in f, global x: both start at 0
for who in ("f", "main", "f"):
    if who == "f":
        OUT3 += str(SX); SX += 1; OUT3 += str(SX)
    else:
        OUT3 += str(GX); GX += 1; OUT3 += str(GX)
assert OUT3 == "010112" and {o["id"]: o["value"] for o in Q3["options"]}["d"] == "`010112`"
r = wc.c_run('#include <stdio.h>\nint x;\nvoid f() {\n    static int x;\n    printf("%d", x);\n    printf("%d", ++x);\n}\n'
             'int main(void) {\n    f();\n    printf("%d", x);\n    printf("%d", ++x);\n    f();\n    return 0;\n}\n')
assert r is None or r == OUT3

# ---------------------------------------------------------------- stage pieces
EX1 = """printf("%d",
   printf("%d%d",
      printf("%d", 11),
      printf("%d", 11)));"""
EX2 = """puts("puts" - strlen("strlen")
             + sizeof"sizeof");"""
EX3 = """int x;
void f() {
    static int x;
    printf("%d", x);
    printf("%d", ++x);
}
void main() {
    f();
    printf("%d", x);
    printf("%d", ++x);
    f();
}"""
PF, SL, SZ, PT = "פְּרִינְט אֶף", "סְטְר לֶן", "סַייז אוֹף", "פּוּטְס"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה סרטון האתגר של מלכודות סי. נפתור יחד שלוש שאלות אמיתיות ממבחנים."),
    P("בכל אחת נכתוב קודם את הכלל שעליו אנחנו נשענים, ורק אחר כך נחשב.", hold=0.4),
], stage='<div class="kicker">T09 · מלכודות C</div><h1>אתגר המלכודות</h1>'
         '<p>שלוש שאלות מלכודת מהמבחנים, צעד אחר צעד.</p>', layout="title")

q1 = Scene("q1", "שאלה ראשונה", [
    P("השאלה הראשונה: מה מדפיסה השורה הזאת? פרשנו אותה כדי לראות מי בתוך מי.", do=show("a-wrap")),
    P(f"הכלל שצריך כאן: {cc('printf')} לא רק מדפיסה. היא גם מחזירה ערך: מספר התווים שהדפיסה.",
      say=f"הכלל שצריך כאן: {PF} לא רק מדפיסה. היא גם מחזירה ערך: מספר התווים שהדפיסה.", do=show("a-c1")),
    P("ולפני שפונקציה רצה, מחושבים כל הארגומנטים שלה. לכן מתחילים מהפנימיות ביותר.", do=show("a-c2")),
    P("שתי הקריאות הפנימיות מדפיסות אחת עשרה. כל אחת מדפיסה שני תווים, ומחזירה שתיים.",
      do=show("a-code-h3", "a-code-h4", "a-out-o0", "a-out-o1", "a-s-s0")),
    P("באיזה סדר הן רצות? התקן לא קובע. אבל הן זהות, ולכן על המסך יש אחת עשרה פעמיים בכל מקרה.", do=show("a-t1")),
    P("עכשיו הקריאה האמצעית מקבלת שתיים ושתיים, ומדפיסה שתיים שתיים. שני תווים, ולכן היא מחזירה שתיים.",
      do=hide("a-code-h3", "a-code-h4") + show("a-code-h2", "a-out-o2", "a-s-s1")),
    P("והחיצונית מקבלת את השתיים הזה ומדפיסה אותו.", do=hide("a-code-h2") + show("a-code-h1", "a-out-o3", "a-s-s2")),
    P("הכול צמוד, בלי רווחים: אחת אחת אחת אחת, שתיים שתיים, שתיים.", do=hide("a-code-h1"), hold=0.3),
    P("המלכודת: לחשוב שהחיצונית מדפיסה מספר גדול, כמו אחת עשרה. היא מדפיסה כמה תווים הודפסו, לא מה.",
      do=show("a-t2"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="a-wrap" class="h">{wc.code("a-code", EX1, size=34)}</div>'
         + ct.steps("a-s", ['printf("%d", 11)  ->  "11",  returns 2',
                            'printf("%d%d", 2, 2)  ->  "22",  returns 2',
                            'printf("%d", 2)  ->  "2"'], size=28)
         + ct.console("a-out", ["11", "11", "22", "2"]) + '</div>',
   panel=f'<div class="qstem"><span class="qid">{Q1["id"]}</span>מהו הפלט? נמקו.</div>'
         + st.card("a-c1", "rule", f"🔑 {cc('printf')} מחזירה את מספר התווים שהדפיסה")
         + st.card("a-c2", "rule", "🔑 הארגומנטים מחושבים לפני הקריאה")
         + st.card("a-t1", "plain", "סדר הארגומנטים לא מוגדר, אבל כאן הם זהים")
         + st.card("a-t2", "trap", "⚠️ מודפס מספר התווים, לא הערך"))

q2 = Scene("q2", "שאלה שנייה", [
    P(f"השאלה השנייה: מה מדפיסה {cc('puts')} כאן? שלוש מילים מוכרות, וכולן מחרוזות.",
      say=f"השאלה השנייה: מה מדפיסה {PT} כאן? שלוש מילים מוכרות, וכולן מחרוזות.", do=show("b-wrap")),
    P(f"נתחיל מ-{cc('strlen')} של המילה סְטְר לֶן: שש אותיות, ותו הסיום לא נספר. שש.",
      say=f"נתחיל מ{SL} של המילה סְטְר לֶן: שש אותיות, ותו הסיום לא נספר. שש.", do=show("b-s-s0")),
    P(f"אחר כך {cc('sizeof')} של המחרוזת סַייז אוֹף: שש אותיות ועוד תו סיום. שבעה בתים.",
      say=f"אחר כך {SZ} של המחרוזת סַייז אוֹף: שש אותיות ועוד תו סיום. שבעה בתים.", do=show("b-s-s1")),
    P("ומה זה המחרוזת פּוּטְס בתוך הביטוי? הכתובת של התו הראשון שלה.", do=show("b-cells", "b-cells-r0", "b-c1")),
    P("כתובת פחות שש ועוד שבע: בסך הכול הזזה של תו אחד קדימה.", do=show("b-s-s2")),
    P("עכשיו הכתובת מצביעה על האות יוּ, ומשם מודפס הכול עד תו הסיום.", do=hide("b-cells-r0") + show("b-cells-r1", "b-cells-x0", "b-out-o0")),
    P("הפלט: יוּ, טִי, אֶס.", hold=0.3),
    P("והמלכודת: מי ששוכח את תו הסיום ונותן לסַייז אוֹף שש, מקבל הזזה אפס ומדפיס את כל המילה.", do=show("b-t")),
    P("הערה למדקדקים: לפי התקן, כתובת שיוצאת מהמערך, כמו פּוּטְס פחות שש, אסורה. הפתרון הרשמי מחשב את ההזזה כולה, אחת.",
      do=show("b-n"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="b-wrap" class="h">{wc.code("b-code", EX2, size=34)}</div>'
         + ct.steps("b-s", ['strlen("strlen")  =  6', 'sizeof"sizeof"  =  6 + 1  =  7',
                            '"puts" - 6 + 7  =  "puts" + 1'], size=30)
         + ct.cells("b-cells", ["p", "u", "t", "s", "\\0"], hidden=True, small=True)
         + ct.console("b-out", ["uts"]) + '</div>',
   panel=f'<div class="qstem"><span class="qid">{Q2["id"]}</span>מהו הפלט? נמקו.</div>'
         + st.card("b-c1", "rule", "🔑 מחרוזת קבועה בביטוי = כתובת התו הראשון")
         + st.card("b-t", "trap", "⚠️ sizeof סופר את תו הסיום, strlen לא")
         + st.card("b-n", "plain", "התקן: כתובת מחוץ למערך אסורה גם באמצע החישוב. במפתח: הזזה נטו +1"))

OPTS3 = [(o["id"], cc(o["value"].strip("`")) if o["value"].startswith("`") else o["value"]) for o in Q3["options"]]
q3 = Scene("q3", "שאלה שלישית", [
    P("השאלה השלישית: מה מדפיסה התוכנית? יש בה שני משתנים בשם אִקְס.", do=show("c-wrap")),
    P("אחד גלובלי, ואחד סְטָטִיק בתוך אֶף. שניהם בלי אתחול, ולכן שניהם מתחילים באפס.", do=show("c-code-h1", "c-code-h3")),
    P("ובתוך אֶף, השם אִקְס מתייחס לסְטָטִיק, שמסתיר את הגלובלי.", do=hide("c-code-h1", "c-code-h3")),
    P("קריאה ראשונה לאֶף: מודפס אפס, ואחרי ההגדלה מודפס אחת.", do=show("c-code-h8", "c-out-o0", "c-out-o1")),
    P("במֵיין אין הסתרה, ולכן זה אִקְס הגלובלי, שאיש לא נגע בו: אפס, ואחרי ההגדלה אחת.",
      do=hide("c-code-h8") + show("c-code-h9", "c-code-h10", "c-out-o2", "c-out-o3")),
    P("קריאה שנייה לאֶף: הסְטָטִיק זוכר את האחת מהפעם הקודמת. מודפס אחת, ואז שתיים.",
      do=hide("c-code-h9", "c-code-h10") + show("c-code-h11", "c-out-o4", "c-out-o5")),
    P("הפלט: אפס, אחת, אפס, אחת, אחת, שתיים.", do=hide("c-code-h11") + show("c-optw", "c-ok-d"), hold=0.3),
    P("המלכודת: לחשוב שהשניים הם אותו משתנה, או שהסְטָטִיק מתאפס בכל קריאה.", do=show("c-t"), hold=0.4),
], stage='<div class="ct-stack">' + f'<div id="c-wrap" class="h">{wc.code("c-code", EX3, size=26)}</div>'
         + ct.console("c-out", list(OUT3)) + '</div>',
   panel=f'<div class="qstem"><span class="qid">{Q3["id"]}</span>מהו הפלט (משמאל לימין)?</div>'
         + f'<div id="c-optw" class="h">{st.options("c", OPTS3[:5])}</div>'
         + st.card("c-t", "trap", "⚠️ static זוכר את ערכו בין קריאות"))

recap = Scene("recap", "סיכום", [
    P("לסיכום האתגר: פונקציה מחשבת קודם את הארגומנטים שלה, ופְּרִינְט אֶף מחזירה כמה תווים הדפיסה.", do=show("r-1")),
    P("סַייז אוֹף של מחרוזת קבועה כולל את תו הסיום, והאורך לא.", do=show("r-2")),
    P("מחרוזת קבועה בתוך ביטוי היא כתובת, וחשבון עליה מזיז אותה. ומשתנה סְטָטִיק זוכר את ערכו.", do=show("r-3")),
    P("בכל שאלה כזאת, כתבו קודם את הכלל, ורק אז חשבו. בהצלחה באתגר!", do=show("r-4"), hold=0.6),
], stage='<div class="ct-stack">' + ct.steps("r-s", ["1111222", "uts", "010112"], size=40, hidden_all=False) + '</div>',
   panel=st.card("r-1", "rule", f"🔑 {cc('printf')} מחזירה מספר תווים")
         + st.card("r-2", "rule", "🔑 sizeof של מחרוזת: כולל \\0")
         + st.card("r-3", "rule", "🔑 מחרוזת בביטוי = כתובת")
         + st.card("r-4", "plain", "קודם הכלל, אחר כך החשבון"))

VIDEO = Video("T09", "c_traps", "אתגר המלכודות", [title, q1, q2, q3, recap],
              bank={"21B-B-Q5": None, "23B-A-Q6": None, "21B-B-Q4a": "d"})
