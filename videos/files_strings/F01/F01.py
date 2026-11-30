# -*- coding: utf-8 -*-
"""F01 · פתיחה, מצבים וכתיבה — video script (build: tools/video/vid.py F01).

Source: courses/files_strings/C01.js (lesson + goal). Exam anchors: 23B-A-Q5a (which puts/fputs pair is equivalent,
key b) and 22B-B-Q4c (the false statement about the modes r, w, r+, w+, key e). The plan gave 23B-A-Q5a to F04, but
it is a puts/fputs question with no feof in it, so it fits this level (fputs vs puts is this level's planned example);
F04 takes 22B-A-Q4a instead. Neither id is a level/boss quiz id, and neither is a content twin of a quiz item.
Avoided on purpose: every C01 quiz case (fopen of a missing file in "r" and what it returns; AB + "w" + fputs("C");
x1 + "a" + fprintf 25; the 7-character count of ab/c/12-3; the line count of puts("a"), fputs("b"), puts("c"); the
order of the open/check/write/close lines as a puzzle). The lesson's own rules (check NULL, "w" empties the file at the
open, fputs adds no newline, puts does) are taught as rules, with new data: XY + "a"/"w" + fputs("ok"), and a
shopping list written with fputs without and with '\\n'.
Every file content is computed in Python and checked by running the C on real files with clang when it is here.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_files_strings as fs
from w_code import cc

# ---------------------------------------------------------------- data (verified)
OLD, ADD = "XY", "ok"
A_PY, W_PY = OLD + ADD, ADD                                         # "a" keeps and appends, "w" empties at the open
assert (A_PY, W_PY) == ("XYok", "ok")
r, files = fs.run({"t1.txt": OLD, "t2.txt": OLD, "t3.txt": OLD},
                  '    FILE *f = fopen("t1.txt", "a"); fputs("ok", f); fclose(f);\n'
                  '    f = fopen("t2.txt", "w"); fputs("ok", f); fclose(f);\n'
                  '    f = fopen("t3.txt", "w"); fclose(f);')
assert files is None or (files["t1.txt"], files["t2.txt"], files["t3.txt"]) == (b"XYok", b"ok", b"")

LIST1_PY, LIST2_PY = "milk" + "eggs", "milk\n" + "eggs\n"
assert LIST1_PY == "milkeggs" and LIST2_PY.split("\n") == ["milk", "eggs", ""]
r, files = fs.run({}, '    FILE *f = fopen("l1.txt", "w"); fputs("milk", f); fputs("eggs", f); fclose(f);\n'
                      '    f = fopen("l2.txt", "w"); fputs("milk\\n", f); fprintf(f, "%s\\n", "eggs"); fclose(f);',
                  out_names=["l1.txt", "l2.txt"])
assert files is None or (files["l1.txt"], files["l2.txt"].replace(b"\r\n", b"\n")) == (b"milkeggs", b"milk\neggs\n")

# exam 23B-A-Q5a: puts adds '\n', fputs does not -> only puts("abc") == fputs("abc\n", stdout)
Q1 = BANK["23B-A-Q5a"]
assert Q1["correctId"] == "b" and [o["id"] for o in Q1["options"]] == list("abcde")
PAIRS = {"a": ('"abc"', '"abc"'), "b": ('"abc"', '"abc\\n"'), "c": ('"abc\\n"', '"abc"'), "d": ('"abc"', '"\\nabc"')}
PY = {"a": ("abc\n", "abc"), "b": ("abc\n", "abc\n"), "c": ("abc\n\n", "abc"), "d": ("abc\n", "\nabc")}
assert [k for k, (x, y) in PY.items() if x == y] == ["b"]
for k, (p, q) in PAIRS.items():
    assert f"puts({p})" in Q1["options"]["abcd".index(k)]["value"]
body = "".join(f'    freopen("p{k}.txt", "w", stdout); puts({p});\n'
               f'    freopen("q{k}.txt", "w", stdout); fputs({q}, stdout);\n' for k, (p, q) in PAIRS.items())
r, files = fs.run({}, body + "    fclose(stdout);", out_names=[f"{c}{k}.txt" for k in PAIRS for c in "pq"])
assert files is None or [k for k in PAIRS if files[f"p{k}.txt"] == files[f"q{k}.txt"]] == ["b"]

# exam 22B-B-Q4c: all four statements about r, w, r+, w+ are true -> the key is e
Q2 = BANK["22B-B-Q4c"]
assert Q2["correctId"] == "e" and [o["id"] for o in Q2["options"]] == list("abcde")
for k, m in zip("abcd", ['"r"', '"w"', '"r+"', '"w+"']):
    assert m in Q2["options"]["abcd".index(k)]["value"]
r, files = fs.run({"m.txt": "Q"},
                  '    FILE *f = fopen("m.txt", "r"); printf("%d ", fputc(65, f) == EOF); fclose(f);\n'
                  '    f = fopen("m.txt", "w"); printf("%d ", fgetc(f) == EOF); fclose(f);\n'
                  '    f = fopen("m.txt", "w+"); fputc(66, f); rewind(f); printf("%d ", fgetc(f)); fclose(f);\n'
                  '    f = fopen("m.txt", "r+"); fputc(67, f); rewind(f); printf("%d", fgetc(f)); fclose(f);')
assert r is None or r == "1 1 66 67"      # r: writing fails; w: reading fails; w+ and r+ both read and write

# ---------------------------------------------------------------- stage pieces
OPEN = """FILE *f = fopen("list.txt", "w");
if (f == NULL)
    return 1;
fputs("milk\\n", f);
fclose(f);"""
CODE_A = """f = fopen("t.txt", "a");
fputs("ok", f);"""
CODE_W = """f = fopen("t.txt", "w");
fputs("ok", f);"""
CODE_L1 = """fputs("milk", f);
fputs("eggs", f);"""
CODE_L2 = """fputs("milk\\n", f);
fprintf(f, "%s\\n", "eggs");"""

# spoken forms (no Latin letters in say=)
FOPEN, FPUTS, PUTS, FCLOSE, FPRINTF = "אֶף אוֹפֶּן", "אֶף פּוּטְס", "פּוּטְס", "אֶף קְלוֹז", "אֶף פְּרִינְט אֶף"
NUL, STDOUT, FILE_ = "נָאל", "סְטַנְדַרְט אַאוּט", "פַייל"
W, A, R = "דַאבֶּל יוּ", "אֵיי", "אָר"
ABC, NL = "אֵיי בִּי סִי", "לוֹכְסָן אֶן"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לפתוח קובץ: באיזה מצב פותחים, איך בודקים שהפתיחה הצליחה, ואיך כותבים אליו."),
    P("ובסוף נפתור שני סעיפים אמיתיים ממבחן, על פונקציות הכתיבה ועל מצבי הפתיחה.", hold=0.4),
], stage='<div class="kicker">F01 · קבצים ומחרוזות</div><h1>פתיחה, מצבים וכתיבה</h1>'
         '<p>לפתוח קובץ במצב הנכון, לבדוק שהפתיחה הצליחה, לכתוב אליו ולסגור אותו.</p>', layout="title")

idea = Scene("idea", "פתיחה וסגירה", [
    P(f"בשפת סי, קובץ פתוח מיוצג על ידי מצביע מטיפוס {cc('FILE *')}.",
      say=f"בשפת סי, קובץ פתוח מיוצג על ידי מצביע מטיפוס {FILE_} כוכבית.", do=show("o-wrap", "o-code-h1")),
    P(f"מקבלים אותו מהפונקציה {cc('fopen')}, עם שני פרמטרים: שם הקובץ, ומצב הפתיחה.",
      say=f"מקבלים אותו מהפונקציה {FOPEN}, עם שני פרמטרים: שם הקובץ, ומצב הפתיחה."),
    P(f"כאן המצב הוא {cc('w')}, כלומר כתיבה. עוד מעט נראה את כל המצבים.",
      say=f"כאן המצב הוא {W}, כלומר כתיבה. עוד מעט נראה את כל המצבים."),
    P(f"הפתיחה יכולה להיכשל, למשל כשאין הרשאה לתיקייה. אז {cc('fopen')} מחזירה {cc('NULL')}.",
      say=f"הפתיחה יכולה להיכשל, למשל כשאין הרשאה לתיקייה. אז {FOPEN} מחזירה {NUL}.",
      do=hide("o-code-h1") + show("o-code-h2", "o-code-h3")),
    P(f"לכן בודקים {cc('NULL')} מיד, לפני כל שימוש. כתיבה דרך מצביע ריק מקריסה את התוכנית.",
      say=f"לכן בודקים {NUL} מיד, לפני כל שימוש. כתיבה דרך מצביע ריק מקריסה את התוכנית.", do=show("i-c1")),
    P(f"אחרי הבדיקה כותבים, כאן עם {cc('fputs')}.", say=f"אחרי הבדיקה כותבים, כאן עם {FPUTS}.",
      do=hide("o-code-h2", "o-code-h3") + show("o-code-h4")),
    P(f"ובסוף סוגרים עם {cc('fclose')}. הסגירה משחררת את הקובץ, ומוודאת שכל מה שנכתב נשמר בו.",
      say=f"ובסוף סוגרים עם {FCLOSE}. הסגירה משחררת את הקובץ, ומוודאת שכל מה שנכתב נשמר בו.",
      do=hide("o-code-h4") + show("o-code-h5", "i-c2"), hold=0.4),
], stage=f'<div id="o-wrap" class="h">{wc.code("o-code", OPEN, size=40)}</div>',
   panel=st.card("i-c1", "rule", f"🔑 {cc('fopen')} נכשלת ← {cc('NULL')}. בודקים מיד אחרי הפתיחה")
         + st.card("i-c2", "rule", f"🔑 פותחים, בודקים, כותבים, סוגרים עם {cc('fclose')}"))

modes = Scene("modes", "מצבי פתיחה", [
    P(f"המצב קובע מה קורה לקובץ ברגע הפתיחה. נראה את זה על קובץ שמכיל שני תווים: {cc('X')} ו-{cc('Y')}.",
      say="המצב קובע מה קורה לקובץ ברגע הפתיחה. נראה את זה על קובץ שמכיל שני תווים: אִקְס ווַואי.", do=show("m-f0")),
    P(f"המצב {cc('r')} הוא קריאה בלבד. הקובץ חייב להיות קיים, ולא כותבים אליו.",
      say=f"המצב {R} הוא קריאה בלבד. הקובץ חייב להיות קיים, ולא כותבים אליו.", do=show("m-r")),
    P(f"המצב {cc('a')} הוא הוספה. התוכן הקיים נשמר, והכתיבה מתחילה בסוף הקובץ.",
      say=f"המצב {A} הוא הוספה. התוכן הקיים נשמר, והכתיבה מתחילה בסוף הקובץ.", do=show("m-ca", "m-fa-p2")),
    P(f"כותבים {cc('ok')}, והתווים נוספים אחרי ה-{cc('Y')}. התוכן עכשיו: {cc('XYok')}.",
      say="כותבים אוֹ קֵיי, והתווים נוספים אחרי הוַואי. התוכן עכשיו: אִקְס, וַואי, אוֹ, קֵיי.",
      do=hide("m-fa-p2") + show("m-fa-t2", "m-fa-t3", "m-a")),
    P(f"עכשיו אותו קוד בדיוק, אבל במצב {cc('w')}.", say=f"עכשיו אותו קוד בדיוק, אבל במצב {W}.",
      do=hide("m-ca") + show("m-cw", "m-sw")),
    P(f"המצב {cc('w')} מוחק את כל התוכן כבר בפתיחה, עוד לפני שכתבנו משהו. הקובץ ריק.",
      say=f"המצב {W} מוחק את כל התוכן כבר בפתיחה, עוד לפני שכתבנו משהו. הקובץ ריק.",
      do=hide("m-w0") + show("m-w1")),
    P(f"ורק אז {cc('fputs')} כותבת {cc('ok')} מההתחלה. התוכן הוא {cc('ok')} בלבד, וה-{cc('XY')} אבד.",
      say=f"ורק אז {FPUTS} כותבת אוֹ קֵיי מההתחלה. התוכן הוא אוֹ קֵיי בלבד, ואִקְס וַואי אבדו.",
      do=hide("m-w1") + show("m-w2", "m-w"), hold=0.3),
    P(f"אם הקובץ לא קיים, גם {cc('w')} וגם {cc('a')} יוצרים אותו.",
      say=f"אם הקובץ לא קיים, גם {W} וגם {A} יוצרים אותו."),
    P(f"עם פלוס, {cc('r+')} ו-{cc('w+')} פותחים לקריאה וגם לכתיבה. ו-{cc('w+')} מוחק בפתיחה, כמו {cc('w')}.",
      say=f"ועם פלוס, {R} פלוס ו{W} פלוס פותחים גם לקריאה וגם לכתיבה. ו{W} פלוס מוחק בפתיחה, כמו {W}.",
      do=show("m-p")),
    P(f"לקבצים בינאריים מוסיפים את האות {cc('b')}, כמו {cc('rb')} ו-{cc('wb')}. עליהם נדבר בהמשך הקורס.",
      say=f"לקבצים בינאריים מוסיפים את האות בִּי, כמו {R} בִּי ו{W} בִּי. עליהם נדבר בהמשך הקורס.", hold=0.4),
], stage='<div class="fs-stack">'
         + f'<div id="m-f0" class="h fs-stack"><div class="swap" style="--swap-h:130px;width:700px">'
           f'<div id="m-ca" class="h">{wc.code("m-codea", CODE_A, size=36)}</div>'
           f'<div id="m-cw" class="h">{wc.code("m-codew", CODE_W, size=36)}</div></div>'
         + '<div class="hint">אחרי <code>"a"</code></div>'
         + fs.cells("m-fa", "XYok", hidden=(2, 3), size=78) + '</div>'
         + '<div id="m-sw" class="h fs-stack"><div class="hint">אחרי <code>"w"</code></div>'
           '<div class="swap" style="--swap-h:130px;width:700px">'
           + f'<div id="m-w0">{fs.cells("m-fw0", "XY", size=78)}</div>'
           + f'<div id="m-w1" class="h">{fs.cells("m-fw1", [], eof=True, size=78, eof_label="ריק")}</div>'
           + f'<div id="m-w2" class="h">{fs.cells("m-fw2", "ok", size=78)}</div></div></div>'
         + '</div>',
   panel=st.card("m-r", "plain", f"{cc('r')} קריאה בלבד. הקובץ חייב להיות קיים")
         + st.card("m-a", "ex", f"{cc('a')} הוספה בסוף: {cc('XY')} ← {cc('XYok')}")
         + st.card("m-w", "trap", f"⚠️ {cc('w')} מוחק בפתיחה: {cc('XY')} ← {cc('ok')}")
         + st.card("m-p", "plain", f"{cc('r+')}, {cc('w+')}: קריאה וגם כתיבה. {cc('w+')} מוחק בפתיחה"))

write = Scene("write", "כתיבה ושורות", [
    P(f"לכתיבה: {cc('fprintf')} כמו {cc('printf')} אבל לקובץ, {cc('fputs')} למחרוזת, ו-{cc('fputc')} לתו.",
      say=f"פונקציות הכתיבה: {FPRINTF} כמו פְּרִינְט אֶף אבל לקובץ, {FPUTS} למחרוזת, ואֶף פּוּט סִי לתו.", do=show("w-c0")),
    P(f"נכתוב רשימת קניות: {cc('milk')} ואחריה {cc('eggs')}, כל מילה בקריאה נפרדת ל-{cc('fputs')}.",
      say=f"נכתוב רשימת קניות: מִילְק ואחריה אֶגְס, כל מילה בקריאה נפרדת ל{FPUTS}.", do=show("w-1")),
    P("התוצאה: שמונה תווים צמודים, בשורה אחת.", do=show("w-f1")),
    P(f"{cc('fputs')} לא מוסיפה ירידת שורה. היא כותבת בדיוק את התווים שקיבלה, ולא יותר.",
      say=f"{FPUTS} לא מוסיפה ירידת שורה. היא כותבת בדיוק את התווים שקיבלה, ולא יותר.", do=show("w-t"), hold=0.3),
    P(f"כדי לקבל שורות, כותבים את {cc(chr(39) + chr(92) + 'n' + chr(39))} בעצמנו: בסוף המחרוזת, או בתבנית של {cc('fprintf')}.",
      say=f"כדי לקבל שורות, כותבים את תו השורה החדשה בעצמנו: בסוף המחרוזת, או בתבנית של {FPRINTF}.",
      do=hide("w-1", "w-f1") + show("w-2")),
    P("עכשיו בקובץ: ארבע אותיות, תו שורה חדשה, ושוב ארבע אותיות ותו שורה חדשה.", do=show("w-f2")),
    P("ועורך טקסט מציג את הקובץ הזה כשתי שורות.", do=show("w-ed"), hold=0.4),
], stage='<div class="fs-stack">'
         + '<div class="swap" style="--swap-h:300px;width:1000px">'
         + f'<div id="w-1" class="h">{wc.code("w-code1", CODE_L1, size=36)}{fs.cells("w-f1", LIST1_PY, size=62)}</div>'
         + f'<div id="w-2" class="h">{wc.code("w-code2", CODE_L2, size=36)}{fs.cells("w-f2", LIST2_PY, size=62)}</div>'
         + '</div>'
         + fs.textfile("w-ed", ["milk", "eggs"], name="list.txt", hidden_box=True)
         + '</div>',
   panel=st.card("w-c0", "plain", f"{cc('fprintf(f, ...)')}<br>{cc('fputs(s, f)')}<br>{cc('fputc(c, f)')}")
         + st.card("w-t", "trap", f"⚠️ {cc('fputs')} לא מוסיפה {cc(chr(39) + chr(92) + 'n' + chr(39))}. ירידת שורה כותבים בעצמנו"))

# ids hidden at start inside the cells rows
OPTS1 = [(k, f'{cc("puts(" + p + ")")} ≡ {cc("fputs(" + q + ", stdout)")}') for k, (p, q) in PAIRS.items()] \
        + [("e", "אף טענה אינה נכונה")]
exam1 = Scene("exam1", "שאלה ממבחן", [
    P(f"שאלה ממבחן: מהי הטענה הנכונה? כל אפשרות משווה קריאה ל-{cc('puts')} לקריאה ל-{cc('fputs')} על המסך.",
      say=f"שאלה ממבחן: מהי הטענה הנכונה? כל אפשרות משווה קריאה ל{PUTS} לקריאה ל{FPUTS} על המסך."),
    P(f"{cc('stdout')} הוא הקובץ של המסך. {cc('fputs')} כותבת אליו בדיוק את התווים שקיבלה, ותו לא.",
      say=f"{STDOUT} הוא הקובץ של המסך. {FPUTS} כותבת אליו בדיוק את התווים שקיבלה, ותו לא.", do=show("e1-c1")),
    P(f"ו-{cc('puts')} שונה: היא כותבת את המחרוזת, ומוסיפה אחריה ירידת שורה.",
      say=f"ו{PUTS} שונה: היא כותבת את המחרוזת, ומוסיפה אחריה ירידת שורה.", do=show("e1-c2")),
    P(f"בזוג הראשון, {cc('puts')} יורדת שורה אחרי {cc('abc')}, ו-{cc('fputs')} לא. הן לא שקולות.",
      say=f"בזוג הראשון, {PUTS} יורדת שורה אחרי {ABC}, ו{FPUTS} לא. הן לא שקולות.", do=show("e1-x-a")),
    P(f"בזוג עם {cc('abc' + chr(92) + 'n')} אצל {cc('fputs')}: שתיהן כותבות {cc('abc')} ואחריו ירידת שורה. שקולות.",
      say=f"בזוג שבו {FPUTS} מקבלת {ABC} {NL}: שתיהן כותבות {ABC} ואחריו ירידת שורה. שקולות.", do=show("e1-ok-b")),
    P(f"כש-{cc('puts')} מקבלת {cc('abc' + chr(92) + 'n')}, יוצאות שתי ירידות שורה, ומ-{cc('fputs')} אף אחת.",
      say=f"כש{PUTS} מקבלת {ABC} {NL}, יוצאות שתי ירידות שורה, ומ{FPUTS} אף אחת.", do=show("e1-x-c")),
    P(f"ובזוג שבו {cc(chr(92) + 'n')} בא לפני {cc('abc')}, ירידת השורה מגיעה בצד הלא נכון.",
      say=f"ובזוג שבו {NL} בא לפני {ABC}, ירידת השורה מגיעה בצד הלא נכון.", do=show("e1-x-d")),
    P("ומכיוון שמצאנו טענה נכונה, האפשרות שאף טענה אינה נכונה נפסלת.", do=show("e1-x-e"), hold=0.3),
    P(f"המלכודת: להניח ש-{cc('fputs')} היא פשוט {cc('puts')} עם קובץ. ההבדל הוא בדיוק תו השורה החדשה.",
      say=f"המלכודת: להניח ש{FPUTS} היא פשוט {PUTS} עם קובץ. ההבדל הוא בדיוק תו השורה החדשה.", do=show("e1-t"), hold=0.4),
], stage=st.options("e1", OPTS1),
   panel=f'<div class="qstem"><span class="qid">{Q1["id"]}</span>מהי הטענה הנכונה?</div>'
         + st.card("e1-c1", "rule", f"{cc('fputs(s, stdout)')}: רק התווים של {cc('s')}")
         + st.card("e1-c2", "rule", f"{cc('puts(s)')}: התווים של {cc('s')} ואחריהם {cc(chr(39) + chr(92) + 'n' + chr(39))}")
         + st.card("e1-t", "trap", f"⚠️ {cc('puts')} מוסיפה ירידת שורה, {cc('fputs')} לא"))

OPTS2 = [("a", f'{cc(chr(34) + "r" + chr(34))} לקריאה, לא לכתיבה'), ("b", f'{cc(chr(34) + "w" + chr(34))} לכתיבה, לא לקריאה'),
         ("c", f'{cc(chr(34) + "r+" + chr(34))} גם לקריאה וגם לכתיבה'), ("d", f'{cc(chr(34) + "w+" + chr(34))} גם לקריאה וגם לכתיבה'),
         ("e", "כל הטענות לעיל נכונות")]
exam2 = Scene("exam2", "סעיף נוסף", [
    P("סעיף נוסף ממבחן: מהי הטענה הלא נכונה על קובץ טקסט שנפתח בכל אחד מהמצבים?"),
    P(f"{cc('r')} מיועד לקריאה ולא לכתיבה. נכון, וזה בדיוק מה שראינו.",
      say=f"{R} מיועד לקריאה ולא לכתיבה. נכון, וזה בדיוק מה שראינו.", do=show("e2-n-a")),
    P(f"{cc('w')} מיועד לכתיבה ולא לקריאה. גם נכון: אין בו קריאה.",
      say=f"{W} מיועד לכתיבה ולא לקריאה. גם נכון: אין בו קריאה.", do=show("e2-n-b")),
    P(f"{cc('r+')} ו-{cc('w+')}: גם קריאה וגם כתיבה. שתי הטענות נכונות.",
      say=f"{R} פלוס ו{W} פלוס: גם קריאה וגם כתיבה. שתי הטענות נכונות.", do=show("e2-n-c", "e2-n-d")),
    P("אף אחת מארבע הטענות אינה שגויה. לכן התשובה היא שכל הטענות לעיל נכונות.", do=show("e2-ok-e"), hold=0.3),
    P(f"המלכודת: לחפש טעות בהבדל בין {cc('w+')} ל-{cc('r+')}. {cc('w+')} אכן מוחק בפתיחה, אבל הטענה לא עוסקת בזה.",
      say=f"המלכודת: לחפש טעות בהבדל בין {W} פלוס ל{R} פלוס. {W} פלוס אכן מוחק בפתיחה, אבל הטענה לא עוסקת בזה.",
      do=show("e2-t"), hold=0.4),
], stage=st.options("e2", OPTS2, notes={k: "נכון" for k in "abcd"}),
   panel=f'<div class="qstem"><span class="qid">{Q2["id"]}</span>מהי הטענה <b>הלא</b> נכונה?</div>'
         + st.card("e2-t", "trap", f"⚠️ {cc('w+')} מוחק בפתיחה, ובכל זאת הוא גם לקריאה וגם לכתיבה"))

recap = Scene("recap", "סיכום", [
    P(f"לסיכום: {cc('fopen')} מחזירה {cc('FILE *')}, או {cc('NULL')} כשנכשלה. בודקים מיד, ובסוף סוגרים.",
      say=f"לסיכום: {FOPEN} מחזירה {FILE_} כוכבית, או {NUL} כשהפתיחה נכשלה. בודקים מיד, ובסוף סוגרים.", do=show("r-1")),
    P(f"{cc('a')} מוסיף בסוף, ו-{cc('w')} מוחק את הקובץ כבר בפתיחה.",
      say=f"{A} מוסיף בסוף, ו{W} מוחק את הקובץ כבר בפתיחה.", do=show("r-2")),
    P(f"{cc('fputs')} כותבת בדיוק את המחרוזת. ירידת שורה מוסיפים בעצמנו.",
      say=f"{FPUTS} כותבת בדיוק את המחרוזת. ירידת שורה מוסיפים בעצמנו.", do=show("r-3")),
    P(f"ו-{cc('puts')} מוסיפה ירידת שורה משלה. נתראה בשלב הבא, שבו נקרא מקבצים.",
      say=f"ו{PUTS} מוסיפה ירידת שורה משלה. נתראה בשלב הבא, שבו נקרא מקבצים.", do=show("r-4"), hold=0.6),
], stage=wc.code("r-code", OPEN, size=40),
   panel=st.card("r-1", "rule", f"🔑 {cc('if (f == NULL)')} מיד אחרי {cc('fopen')}")
         + st.card("r-2", "rule", f"🔑 {cc('a')} מוסיף · {cc('w')} מוחק בפתיחה")
         + st.card("r-3", "rule", f"🔑 {cc('fputs')}: בלי {cc(chr(39) + chr(92) + 'n' + chr(39))} אוטומטי")
         + st.card("r-4", "trap", f"⚠️ {cc('puts')} = המחרוזת + {cc(chr(39) + chr(92) + 'n' + chr(39))}"))

VIDEO = Video("F01", "files_strings", "פתיחה, מצבים וכתיבה", [title, idea, modes, write, exam1, exam2, recap],
              bank={"23B-A-Q5a": "b", "22B-B-Q4c": "e"})
