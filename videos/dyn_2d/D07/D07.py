# -*- coding: utf-8 -*-
"""D07 · מערך של מבנים ו-realloc — video script (build: tools/video/vid.py D07).

Source: courses/dyn_2d/C07.js (lesson + goal). Exam anchor: 24B-B-Q5b (p = (int*)realloc(NULL, sizeof(int)):
key c, one int is allocated, since realloc(NULL, size) acts as malloc(size)), an MCQ that no guided quiz uses; solved
in full with its traps (sizeof(int) is bytes, not one byte; NULL is a valid first argument). 22B-A-Q4c (malloc(0)) is
not used: its answer is implementation-defined.
Avoided on purpose: every C07 quiz case (calloc(3, sizeof(dyn_array)) printing B[1].size and ptr; sizeof(dyn_array)
= 16; the realloc(tmp, ___) blank; the order task; the i % A[j] bug), the divisibility task of the lesson (it is the
boss item 24B-A-Q2), and realloc(p, 0). Worked example: a new function tens() that puts the numbers of
{5, 23, 17, 8, 21, 2} into 3 buckets by their tens digit (B[0] = 5 8 2, B[1] = 17, B[2] = 23 21), each row filled in
a full-size temporary array and shrunk with realloc(tmp, k * sizeof(int)).
Every value is computed here and checked by compiling the C with clang when it is on the machine.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_dyn_2d as d2
from w_code import cc

# ---------------------------------------------------------------- data (verified)
A = [5, 23, 17, 8, 21, 2]
NB = 3
BUCK = [[x for x in A if x // 10 == i] for i in range(NB)]
assert BUCK == [[5, 8, 2], [17], [23, 21]] and all(BUCK)
TYPE = """typedef struct
{
    int size;
    int *ptr;
} dyn_array;"""
TENS = """dyn_array *tens(int *A, int sz, int n)
{
    int i, j, k;
    dyn_array *B = (dyn_array *)calloc(n, sizeof(dyn_array));
    for (i = 0; i < n; i++)
    {
        int *tmp = (int *)calloc(sz, sizeof(int));
        for (j = 0, k = 0; j < sz; j++)
            if (A[j] / 10 == i)
                tmp[k++] = A[j];
        if (k == 0) { free(tmp); continue; }
        B[i].ptr = (int *)realloc(tmp, k * sizeof(int));
        B[i].size = k;
    }
    return B;
}"""
r = wc.c_run(d2.c_main(TYPE + "\n" + TENS + "\n",
                       f"    int A[] = {{{', '.join(map(str, A))}}}, i, j;\n    dyn_array *B = tens(A, 6, {NB});\n"
                       '    for (i = 0; i < 3; i++) { printf("%d:", B[i].size); for (j = 0; j < B[i].size; j++) printf(" %d", B[i].ptr[j]); printf(" "); }\n'
                       '    dyn_array *E = tens(A, 6, 5);\n    printf("| %d %d", E[4].size, E[4].ptr == NULL);'))
assert r is None or r == "3: 5 8 2 1: 17 2: 23 21 | 0 1"
assert BUCK[2][1] == 21
assert [x for x in A if x // 10 == 4] == []           # bucket 4 is empty: size 0, ptr NULL

# exam 24B-B-Q5b
Q = BANK["24B-B-Q5b"]
assert "realloc(NULL, sizeof(int))" in Q["question"] and Q["correctId"] == "c"
OPTS = {o["id"]: o["value"] for o in Q["options"]}
assert OPTS["c"] == "יוקצה משתנה אחד מסוג `int`" and OPTS["a"] == "יוקצה בית אחד"
r = wc.c_run(d2.c_main("", '    int *p = (int *)realloc(NULL, sizeof(int));\n    *p = 41;\n'
                       '    printf("%d %d %d", p != NULL, *p + 1, (int)sizeof(int));\n    free(p);'))
assert r is None or r == "1 42 4"


def md(s):
    parts = s.split("`")
    return "".join(cc(x) if k % 2 else x for k, x in enumerate(parts))


TMP, KK, PS = "טֶמְפּ", "קֵיי", "פִּי"
EMPTY = [None] * NB

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נבנה מערך של מבנים, שכל אחד מהם מחזיק מערך דינמי ואת הגודל שלו.", hold=0.2),
    P("נמלא כל שורה, נקטין אותה עם ריאלוק, ונפתור שאלה ממבחן.", hold=0.4),
], stage='<div class="kicker">D07 · מערכים דינמיים ודו-ממדיים</div><h1>מערך של מבנים ו-realloc</h1>'
         '<p>struct {size, ptr}, מילוי של כל שורה, והקטנה עם realloc.</p>', layout="title")

struct = Scene("struct", "שורה עם גודל", [
    P("במערך משונן היינו צריכים מערך גדלים נפרד. אפשר גם לארוז כל שורה יחד עם הגודל שלה, במבנה אחד.",
      do=show("s-code")),
    P(f"השדה {cc('size')} הוא מספר האיברים, ו-{cc('ptr')} מצביע לתחילת המערך.",
      say="השדה סַייז הוא מספר האיברים, ופּוֹיְנְטֶר מצביע לתחילת המערך.", do=show("s-code-h3", "s-code-h4")),
    P("ומערך של מבנים כאלה הוא בעצם מטריצה משוננת, שכל שורה בה יודעת מה האורך שלה.",
      do=hide("s-code-h3", "s-code-h4") + show("s-m")),
    P(f"מקצים אותו עם {cc('calloc')}. האיפוס נותן לכל מבנה גודל אפס ומצביע ריק: בדיוק שורה ריקה.",
      say="מקצים אותו עם קָאלוֹק. האיפוס נותן לכל מבנה גודל אפס ומצביע ריק: בדיוק שורה ריקה.",
      do=show("s-m-hs0", "s-m-hs1", "s-m-hs2", "s-c1")),
    P(f"לשדות ניגשים עם נקודה: {cc('B[i].size')}. כי {cc('B[i]')} הוא מבנה, ולא מצביע למבנה.",
      say="לשדות ניגשים עם נקודה: בִּי באינדקס אַיי, נקודה, סַייז. כי בִּי באינדקס אַיי הוא מבנה, ולא מצביע למבנה.",
      do=hide("s-m-hs0", "s-m-hs1", "s-m-hs2") + show("s-c2"), hold=0.4),
], stage='<div class="d2-stack">' + wc.code("s-code", TYPE, size=30)
         + d2.matrix("s-m", EMPTY, name="B", structs=True, hidden=True, maxw=520) + '</div>',
   panel=st.card("s-c1", "rule", f"🔑 {cc('calloc')}: {cc('size = 0')}, {cc('ptr = NULL')} בכל מבנה")
         + st.card("s-c2", "ex", f"{cc('B[i].size')} · {cc('B[i].ptr[j]')}"))

fill = Scene("fill", "מילוי שורה", [
    P("דוגמה: נמיין את המספרים של המערך לפי ספרת העשרות. שלוש קבוצות: מתחת לעשר, העשרות, והעשרים.",
      do=show("f-a", "f-code")),
    P("הבעיה: לפני שעוברים על המערך, לא יודעים כמה מספרים ייכנסו לכל קבוצה.", do=show("f-code-h5")),
    P(f"אז מקצים מערך זמני בגודל המקסימלי: כל שישת המספרים.", do=hide("f-code-h5") + show("f-code-h7", "f-t")),
    P(f"עוברים וממלאים. לקבוצה אפס נכנסים חמש, שמונה ושתיים, ו-{cc('k')} מגיע לשלוש.",
      say=f"עוברים וממלאים. לקבוצה אפס נכנסים חמש, שמונה ושתיים, ו{KK} מגיע לשלוש.",
      do=hide("f-code-h7") + show("f-code-h8", "f-code-h9", "f-code-h10", "f-a-hc0", "f-a-hc3", "f-a-hc5", "f-t-v0", "f-t-v1", "f-t-v2")),
    P("שלושה תאים בשימוש, ושלושה מבוזבזים. כאן נכנס ריאלוק.",
      do=hide("f-code-h8", "f-code-h9", "f-code-h10", "f-a-hc0", "f-a-hc3", "f-a-hc5") + show("f-t-hc3", "f-t-hc4", "f-t-hc5")),
    P(f"ריאלוק מקבל מצביע ו<b>גודל חדש בבתים</b>: {cc('k')} כפול גודל של מספר שלם. הוא מקטין את הבלוק, ושומר את התוכן.",
      say=f"ריאלוק מקבל מצביע וגודל חדש בבתים: {KK} כפול גודל של מספר שלם. הוא מקטין את הבלוק, ושומר את התוכן.",
      do=hide("f-t-hc3", "f-t-hc4", "f-t-hc5") + show("f-code-h12", "f-c1")),
    P("את הכתובת שהוא מחזיר שומרים בשדה המצביע, ואת קֵיי בשדה הגודל.",
      do=hide("f-code-h12") + show("f-code-h13", "f-m-row0", "f-m-outer")),
    P("וכך גם שתי הקבוצות האחרות: שבע עשרה לבד, ועשרים ושלוש עם עשרים ואחת.",
      do=hide("f-code-h13") + show("f-m-row1", "f-m-row2"), hold=0.3),
    P("ואם קבוצה יוצאת ריקה? לא קוראים לריאלוק עם אפס, זה תלוי במימוש. משחררים, ומשאירים את האפס והמצביע הריק.",
      do=show("f-code-h11", "f-c2"), hold=0.4),
], stage='<div class="d2-row">' + wc.code("f-code", TENS, size=17).replace('class="code ', 'class="code h ', 1)
         + '<div class="d2-stack">' + d2.arr("f-a", A, name="A", maxw=520, hidden=True)
         + d2.arr("f-t", BUCK[0] + [None] * 3, name="tmp", vals_hidden=True, maxw=520, hidden=True)
         + d2.matrix("f-m", BUCK, name="B", structs=True, build=True, maxw=520) + '</div></div>',
   panel=st.card("f-c1", "rule", f"🔑 {cc('realloc(tmp, k * sizeof(int))')}: הגודל בבתים")
         + st.card("f-c2", "trap", f"⚠️ {cc('k == 0')}: {cc('free(tmp)')}, בלי {cc('realloc')} לאפס"))

opts = [(k, md(OPTS[k])) for k in "abcde"]
FREES = """for (i = 0; i < n; i++)
    free(B[i].ptr);
free(B);"""
use = Scene("use", "קריאה ושחרור", [
    P("איך קוראים מהתוצאה? כל מבנה הוא שורה שיודעת את האורך שלה.", do=show("u-m")),
    P("למשל קבוצה שתיים: השדה גודל שווה שתיים, והמצביע מוביל למערך עם עשרים ושלוש ועשרים ואחת.",
      do=show("u-m-hs2", "u-m-hr2")),
    P("האיבר השני בקבוצה הזאת הוא עשרים ואחת: בִּי באינדקס שתיים, נקודה, המצביע, ואז אינדקס אחת.",
      do=hide("u-m-hs2", "u-m-hr2") + show("u-m-hc2_1", "u-c1")),
    P("ולולאה על שורה רצה עד השדה גודל של אותו מבנה, בלי שום מערך גדלים נפרד.", do=hide("u-m-hc2_1")),
    P("ושחרור? בדיוק כמו במטריצה: קודם המערך הפנימי של כל מבנה, ורק בסוף את מערך המבנים עצמו.",
      do=show("u-code", "u-code-h2", "u-m-x0", "u-m-x1", "u-m-x2")),
    P("ומבנה עם מצביע ריק לא מפריע: שחרור של נָאל לא עושה כלום.",
      do=hide("u-code-h2") + show("u-code-h3", "u-m-xo", "u-r"), hold=0.4),
], stage='<div class="d2-stack">' + d2.matrix("u-m", BUCK, name="B", structs=True, hidden=True, maxw=620)
         + wc.code("u-code", FREES, size=30).replace('class="code ', 'class="code h ', 1) + '</div>',
   panel=st.card("u-c1", "ex", f"{cc('B[2].ptr[1]')} = 21")
         + st.card("u-r", "rule", f"🔑 {cc('free(B[i].ptr)')} לכל מבנה, ואז {cc('free(B)')}"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן על ריאלוק. נתון מצביע למספר שלם, ומבצעים את הפעולה הזאת.", do=show("e-code", "e-opts")),
    P("שימו לב: המצביע שמועבר לריאלוק הוא נָאל. אין שום בלוק קיים להגדיל או להקטין."),
    P("זה מקרה מוגדר: ריאלוק עם נָאל מתנהג בדיוק כמו מאלוק עם אותו גודל.", do=show("e-s1")),
    P("והגודל הוא גודל של מספר שלם: ארבעה בתים. כלומר מוקצה מקום למשתנה אחד מטיפוס אִינְט.",
      do=show("e-ok-c", "e-s2"), hold=0.3),
    P("ולמה לא בית אחד? כי הארגומנט נמדד בבתים, וגודל של מספר שלם הוא ארבעה בתים, לא אחד.", do=show("e-x-a")),
    P("ולמה לא נָאל או שגיאת ריצה? כי נָאל הוא ארגומנט ראשון חוקי לגמרי. אין כאן שום תקלה.",
      do=show("e-x-b", "e-x-d", "e-x-e", "e-t"), hold=0.4),
], stage='<div class="d2-stack">' + wc.code("e-code", "p = (int*)realloc(NULL, sizeof(int));", size=34)
         + st.card("e-s1", "ex", f"{cc('realloc(NULL, n)')} ≡ {cc('malloc(n)')}")
         + st.card("e-s2", "ex", f"{cc('sizeof(int)')} = 4 בתים = <b>{cc('int')} אחד</b>")
         + st.card("e-t", "trap", f"⚠️ {cc('NULL')} כארגומנט ראשון: מותר, לא שגיאה") + '</div>',
   panel=f'<div class="qstem"><span class="qid">{Q["id"]}</span>מה יקרה אחרי {cc("realloc(NULL, sizeof(int))")}?</div>'
         + st.options("e", opts))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מבנה עם גודל ומצביע מייצג שורה שיודעת את האורך שלה.", do=show("r-1")),
    P("מערך של מבנים מקצים עם קאלוק, וכל מבנה מתחיל כשורה ריקה.", do=show("r-2")),
    P("ממלאים במערך זמני בגודל מקסימלי, ומקטינים עם ריאלוק. הגודל בבתים.", do=show("r-3")),
    P("וריאלוק עם נָאל הוא פשוט מאלוק. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="d2-stack">' + d2.matrix("r-m", BUCK, name="B", structs=True, maxw=620) + '</div>',
   panel=st.card("r-1", "rule", f"🔑 {cc('struct { int size; int *ptr; }')}")
         + st.card("r-2", "rule", f"🔑 {cc('calloc')}: גודל 0, {cc('NULL')}")
         + st.card("r-3", "rule", f"🔑 {cc('realloc(tmp, k * sizeof(int))')}")
         + st.card("r-4", "rule", f"🔑 {cc('realloc(NULL, n)')} = {cc('malloc(n)')}"))

VIDEO = Video("D07", "dyn_2d", "מערך של מבנים ו-realloc", [title, struct, fill, use, exam, recap], bank={"24B-B-Q5b": "c"})
