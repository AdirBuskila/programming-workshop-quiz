# -*- coding: utf-8 -*-
"""F08 · מבחן גמר: שאלות מהמבחן — boss walkthrough (build: tools/video/vid.py F08).

Source: courses/files_strings/C08.js (boss: true; its checklist is the video's frame). Exam anchors, none of them in
the boss quiz (24B-A-Q6, 25B-A-Q3, 25B-B-Q3, 24B-B-Q3) or any level quiz: 23B-B-Q2 (appropriateFilm: binary file of
film records -> dynamic array of the rare old films, two passes with rewind) and 22B-B-Q3 (appropriateCar: binary file
of car records -> linked list of price and year, with a dummy head). Both are walked through on the exam's own example.
21B-B-Q1 (merge sorted lines) was left out: its official solution needs a correction (see the bank note) and does not
fit a 5-minute walkthrough next to the other two.
Avoided on purpose: the boss items' content (fgets(st, 2, f) output, whole word with strcmp, text to binary with
%9s%30s%lf, unique letters / reversed lines), and C05-Q5's apartments (the films question has other fields).
Every verdict and result is computed in Python and checked by running the official solutions with clang when it is here.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_files_strings as fs
from w_code import cc

# ---------------------------------------------------------------- data (verified)
Q1 = BANK["23B-B-Q2"]
S1 = Q1["solution"]
assert "correctId" not in Q1 and "rewind(fptr);" in S1 and "unit.copies <= copies_limit && unit.year <= last_year" in S1
FILMS = [("A346-f", 2, 1967), ("D8120-fx", 4, 1960), ("S516-t", 1, 1970), ("R11-v", 2, 1972), ("G555-xx", 3, 2010)]
LIM, LAST = 2, 1970
OK1 = [c <= LIM and y <= LAST for _, c, y in FILMS]
RES1 = [f[0] for f, ok in zip(FILMS, OK1) if ok]
assert OK1 == [True, False, True, False, False] and RES1 == ["A346-f", "S516-t"]
assert FILMS[2][2] == LAST                                  # 1970 itself is "not after 1970": kept
PRE1 = "typedef struct { char film_code[10]; int copies; int year; } film;\n" + S1.split("```c")[1].split("```")[0]
init1 = ", ".join(f'{{"{c}", {n}, {y}}}' for c, n, y in FILMS)
out, _ = fs.run({}, f'    film all[5] = {{{init1}}}, *r; int size, i;\n'
                    '    FILE *f = fopen("films.bin", "wb"); fwrite(all, sizeof(film), 5, f); fclose(f);\n'
                    '    r = appropriateFilm("films.bin", 2, 1970, &size);\n'
                    '    printf("%d", size); for (i = 0; i < size; i++) printf(" %s", r[i].film_code);\n'
                    '    r = appropriateFilm("none.bin", 2, 1970, &size); printf(" | %d %d", size, r == NULL);', pre=PRE1)
assert out is None or out == "2 A346-f S516-t | 0 1"

Q2 = BANK["22B-B-Q3"]
S2 = Q2["solution"]
assert "correctId" not in Q2 and "strcmp(unit.model, desired_model) == 0" in S2 and "//dummy item" in S2
CARS = [("Subaru", 90000, 2019), ("Mazda", 95000, 2020), ("Subaru", 10000, 2009), ("Toyota", 200000, 2022),
        ("Subaru", 25000, 2012)]
MODEL, MAXP, MINY = "Subaru", 100000, 2010
WHY2 = []
for m, p, y in CARS:
    WHY2.append("ok" if (m == MODEL and p <= MAXP and y >= MINY) else
                "model" if m != MODEL else "price" if p > MAXP else "year")
RES2 = [(p, y) for (m, p, y), w in zip(CARS, WHY2) if w == "ok"]
assert WHY2 == ["ok", "model", "year", "model", "ok"] and RES2 == [(90000, 2019), (25000, 2012)]
PRE2 = ("typedef struct { char model[20]; int price; int year; } car;\n"
        + S2.split("```c")[1].split("```")[0])
init2 = ", ".join(f'{{"{m}", {p}, {y}}}' for m, p, y in CARS)
out, _ = fs.run({}, f'    car all[5] = {{{init2}}}; Item *p;\n'
                    '    FILE *f = fopen("cars.bin", "wb"); fwrite(all, sizeof(car), 5, f); fclose(f);\n'
                    '    for (p = appropriateCar("cars.bin", "Subaru", 100000, 2010); p; p = p->next)\n'
                    '        printf("%d|%d ", p->price, p->year);', pre=PRE2)
assert out is None or out == "90000|2019 25000|2012"

# ---------------------------------------------------------------- stage pieces
CODE1 = """fread(&unit, sizeof(film), 1, fptr);
while (!feof(fptr))
{
    if (unit.copies <= copies_limit && unit.year <= last_year)
        (*size)++;
    fread(&unit, sizeof(film), 1, fptr);
}
if (*size == 0) { fclose(fptr); return NULL; }
arr = (film *)calloc(*size, sizeof(film));
rewind(fptr);
/* the same loop again: arr[i++] = unit; */"""
CODE2 = """curr = lst = (Item *)malloc(sizeof(Item));   /* dummy */
fread(&unit, sizeof(car), 1, fptr);
while (!feof(fptr))
{
    if (strcmp(unit.model, desired_model) == 0 &&
        unit.price <= max_price && unit.year >= min_year)
    {
        curr->next = (Item *)malloc(sizeof(Item));
        curr = curr->next;
        curr->price = unit.price;  curr->year = unit.year;
    }
    fread(&unit, sizeof(car), 1, fptr);
}
curr->next = NULL;
curr = lst;  lst = lst->next;  free(curr);   /* drop the dummy */"""

FREAD, FEOF, REWIND, CALLOC, STRCMP, NUL = "אֶף רִיד", "אֶף אִי אוֹ אֶף", "רִיוַוינְד", "קָאלוֹק", "סְטְר קוֹמְפֵּר", "נָאל"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה מבחן הגמר של הקורס: נפתור יחד שתי שאלות קבצים מלאות, מהמבחנים עצמם."),
    P("בשתיהן קובץ בינארי של רשומות, סינון לפי תנאים, ומבנה נתונים חדש שנבנה מהתוצאה.", hold=0.4),
], stage='<div class="kicker">F08 · קבצים ומחרוזות</div><h1>מבחן גמר: שאלות מהמבחן</h1>'
         '<p>שאלות קבצים בגודל של שאלת מבחן אמיתית.</p>', layout="title")

plan = Scene("plan", "לפני שכותבים", [
    P("לפני שכותבים שורה אחת, עונים על ארבע שאלות.", do=show("p-0")),
    P(f"איזה קובץ זה? כאן בינארי, ולכן פותחים עם {cc('rb')} וקוראים עם {cc('fread')}.",
      say=f"איזה קובץ זה? כאן בינארי, ולכן פותחים עם אָר בִּי וקוראים עם {FREAD}.", do=show("p-1")),
    P("מה מחזירים כשהקובץ לא נפתח? השאלה תמיד אומרת, ובודקים את זה ראשון.", do=show("p-2")),
    P("איך נעצרת הלולאה? לפי ערך ההחזרה של הקריאה, או בצורה שקוראת לפני הלולאה ובסוף הגוף.", do=show("p-3")),
    P("ולסגור את הקובץ בכל דרך יציאה, גם ביציאה המוקדמת.", do=show("p-4"), hold=0.3),
], stage='<div class="fs-stack">' + st.card("p-0", "plain", "<b>ארבע שאלות לפני הקוד</b>")
         + st.card("p-1", "ex", f"1. טקסט או בינארי? {cc(chr(34) + 'rb' + chr(34))} + {cc('fread')}")
         + st.card("p-2", "ex", f"2. מה מחזירים כשהקובץ לא נפתח?")
         + st.card("p-3", "ex", "3. איך הלולאה נעצרת?")
         + st.card("p-4", "ex", f"4. {cc('fclose')} בכל יציאה") + '</div>')

FROWS = [(c, n, y) for c, n, y in FILMS]
q1 = Scene("films", "שאלה 1: סרטים", [
    P("שאלה ראשונה: בקובץ בינארי רשומות של סרטים. קוד הסרט, מספר העותקים, ושנת ההפקה.", do=show("a-recs")),
    P("צריך להחזיר מערך דינמי של הסרטים הנדירים והישנים: עד שני עותקים, ושנה לא אחרי אלף תשע מאות ושבעים.",
      do=show("a-c0")),
    P("ואת גודל המערך מעבירים דרך מצביע. ואם אין אף סרט כזה, או שהקובץ לא נפתח, מחזירים נָאל ואפס.",
      do=show("a-c1")),
    P("את הגודל צריך לפני ההקצאה, ולכן שני מעברים. המעבר הראשון רק סופר.", do=show("a-wrap", "a-code-h1", "a-code-h2")),
    P("הסרט הראשון: שני עותקים, אלף תשע מאות שישים ושבע. שני התנאים מתקיימים.",
      do=hide("a-code-h1", "a-code-h2") + show("a-code-h4", "a-code-h5", "a-recs-r0", "a-recs-ok0")),
    P("השני ישן, אבל יש לו ארבעה עותקים. הוא נופל.", do=hide("a-recs-r0") + show("a-recs-r1", "a-recs-no1")),
    P("השלישי: עותק אחד, ושנת אלף תשע מאות ושבעים בדיוק. לא אחרי שבעים, ולכן גם הוא נכנס.",
      do=hide("a-recs-r1") + show("a-recs-r2", "a-recs-ok2", "a-t1")),
    P("הרביעי מאוחר מדי, והחמישי גם מאוחר וגם עם שלושה עותקים. הגודל: שתיים.",
      do=hide("a-recs-r2") + show("a-recs-no3", "a-recs-no4", "a-n-v2")),
    P("שימו לב לצורת הלולאה: קריאה לפני הלולאה, ועוד קריאה בסוף הגוף. הבדיקה באה מיד אחרי קריאה.",
      do=hide("a-code-h4", "a-code-h5") + show("a-code-h1", "a-code-h6")),
    P(f"אם הגודל אפס, סוגרים את הקובץ ומחזירים {cc('NULL')}. אחרת מקצים מערך של שני סרטים.",
      say=f"אם הגודל אפס, סוגרים את הקובץ ומחזירים {NUL}. אחרת מקצים מערך של שני סרטים.",
      do=hide("a-code-h1", "a-code-h6") + show("a-code-h8", "a-code-h9")),
    P(f"ו-{cc('rewind')} מחזירה את הסמן להתחלה. המעבר השני זהה, רק שבמקום לספור הוא מעתיק כל סרט מתאים למערך.",
      say=f"ו{REWIND} מחזירה את הסמן להתחלה. המעבר השני זהה, רק שבמקום לספור הוא מעתיק כל סרט מתאים למערך.",
      do=hide("a-code-h8", "a-code-h9") + show("a-code-h10", "a-code-h11", "a-res")),
    P("המלכודת: לשכוח את המצביע של הגודל. הגודל חייב להתעדכן גם במסלול שמחזיר נָאל.",
      do=show("a-t2"), hold=0.4),
], stage='<div class="fs-stack">' + f'<div id="a-wrap" class="h">{wc.code("a-code", CODE1, size=22)}</div>'
         + f'<div id="a-recs" class="h">{fs.records("a-recs", ["film_code", "copies", "year"], FROWS, size=24, name="films.bin")}</div>'
         + '</div>',
   panel=f'<div class="qstem"><span class="qid">{Q1["id"]}</span>החזירו מערך סרטים: עד <code>copies_limit</code> '
         'עותקים, שנה עד <code>last_year</code>.</div>'
         + st.card("a-c0", "ex", "<code>copies_limit = 2</code>, <code>last_year = 1970</code>")
         + st.card("a-c1", "plain", "אין התאמה או אין קובץ ← <code>NULL</code> ו-<code>0</code>")
         + '<div class="fs-row">' + fs.var("a-n", "*size", ["0", "1", "2"])
         + f'<div id="a-res" class="card ex h" dir="ltr" style="white-space:nowrap"><code style="font-size:26px">{" ".join(str(x) for x in RES1)}</code></div></div>'
         + st.card("a-t1", "trap", "⚠️ \"לא אחרי 1970\" כולל את 1970: <code>&lt;=</code>")
         + st.card("a-t2", "trap", "⚠️ גם ב-<code>NULL</code>: <code>*size = 0</code>"))

CROWS = [(m, p, y) for m, p, y in CARS]
q2 = Scene("cars", "שאלה 2: מכוניות", [
    P("שאלה שנייה: קובץ בינארי של מכוניות. דגם, מחיר ושנת ייצור.", do=show("b-recs")),
    P("צריך לבנות רשימה מקושרת של המחיר והשנה של כל מכונית מהדגם המבוקש, במחיר עד מאה אלף, משנת אלפיים ועשר והלאה.",
      do=show("b-c0")),
    P(f"השוואת הדגם נעשית עם {cc('strcmp')}. שני מערכים של תווים לא משווים בשווה שווה, כי אז משווים כתובות.",
      say=f"השוואת הדגם נעשית עם {STRCMP}. שני מערכים של תווים לא משווים בשווה שווה, כי אז משווים כתובות.",
      do=show("b-wrap", "b-code-h5", "b-t1")),
    P("הסובארו הראשונה מתאימה בכל שלושת התנאים.", do=hide("b-code-h5") + show("b-recs-r0", "b-recs-ok0")),
    P("המאזדה נופלת על הדגם. הסובארו השנייה זולה, אבל משנת אלפיים ותשע. היא נופלת על השנה.",
      do=hide("b-recs-r0") + show("b-recs-no1", "b-recs-no2")),
    P("הטויוטה נופלת, והסובארו האחרונה, עשרים וחמשת אלפים משנת אלפיים ושתים עשרה, מתאימה.",
      do=show("b-recs-no3", "b-recs-ok4")),
    P("ואיך בונים את הרשימה בסדר הקובץ? הפתרון הרשמי מתחיל באיבר דמה, ומצביע שעומד תמיד על האיבר האחרון.",
      do=show("b-code-h1")),
    P("כל מכונית מתאימה מקבלת איבר חדש, שמתחבר אחרי האחרון, והמצביע מתקדם אליו.",
      do=hide("b-code-h1") + show("b-code-h8", "b-code-h9", "b-code-h10")),
    P(f"בסוף סוגרים את הרשימה עם {cc('NULL')}, ומשחררים את הדמה. הראש הוא האיבר שאחריה.",
      say=f"בסוף סוגרים את הרשימה עם {NUL}, ומשחררים את הדמה. הראש הוא האיבר שאחריה.",
      do=hide("b-code-h8", "b-code-h9", "b-code-h10") + show("b-code-h14", "b-code-h15", "b-res")),
    P(f"ואם אף מכונית לא התאימה? האיבר שאחרי הדמה הוא {cc('NULL')}, והפונקציה מחזירה {cc('NULL')}, כמו שנדרש.",
      say=f"ואם אף מכונית לא התאימה? האיבר שאחרי הדמה הוא {NUL}, והפונקציה מחזירה {NUL}, כמו שנדרש.",
      do=show("b-c2"), hold=0.4),
], stage='<div class="fs-stack">' + f'<div id="b-wrap" class="h">{wc.code("b-code", CODE2, size=17)}</div>'
         + f'<div id="b-recs" class="h">{fs.records("b-recs", ["model", "price", "year"], CROWS, size=19, name="cars.bin")}</div>'
         + '</div>',
   panel=f'<div class="qstem"><span class="qid">{Q2["id"]}</span>בנו רשימה של מחיר ושנה לכל מכונית מהדגם '
         'המבוקש, במחיר עד <code>max_price</code> ומשנת <code>min_year</code>.</div>'
         + st.card("b-c0", "ex", "<code>\"Subaru\"</code>, <code>100,000</code>, <code>2010</code>")
         + st.card("b-t1", "trap", f"⚠️ מחרוזות: {cc('strcmp(...) == 0')}, לא {cc('==')}")
         + f'<div id="b-res" class="card ex h" dir="ltr"><code>[90000 | 2019] → [25000 | 2012] → NULL</code></div>'
         + st.card("b-c2", "rule", "🔑 איבר דמה: אין מקרה מיוחד לרשימה ריקה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בשתי השאלות קראנו רשומות בינאריות, וסיננו לפי כמה תנאים יחד, עם וגם.", do=show("r-1")),
    P("כשצריך מערך, סופרים במעבר ראשון, מקצים, מחזירים את הסמן להתחלה, וממלאים.", do=show("r-2")),
    P("כשצריך רשימה, איבר דמה ומצביע לאחרון שומרים את סדר הקובץ.", do=show("r-3")),
    P(f"ובכל מסלול: בודקים את הפתיחה, מעדכנים את מה שמועבר דרך מצביעים, וסוגרים. בהצלחה במבחן!",
      do=show("r-4"), hold=0.6),
], stage='<div class="fs-stack">' + st.card("r-1", "rule", f"🔑 תנאים יחד: {cc('&&')}")
         + st.card("r-2", "rule", f"🔑 מערך: ספירה ← {cc('calloc')} ← {cc('rewind')} ← מילוי")
         + st.card("r-3", "rule", "🔑 רשימה: איבר דמה + מצביע לאחרון")
         + st.card("r-4", "trap", f"⚠️ {cc('*size')} ו-{cc('fclose')} בכל מסלול יציאה") + '</div>')

VIDEO = Video("F08", "files_strings", "מבחן גמר: שאלות מהמבחן", [title, plan, q1, q2, recap],
              bank={"23B-B-Q2": None, "22B-B-Q3": None})
