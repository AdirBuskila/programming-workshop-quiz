# -*- coding: utf-8 -*-
"""F03 · תו אחר תו ושורה אחר שורה — video script (build: tools/video/vid.py F03).

Source: courses/files_strings/C03.js (lesson + goal). Exam anchor: 19B-B-Q1 (copy a text file line by line and add a
check number and a check character at the end of each line), an open question no guided quiz uses. The video solves
it with the official fgetc loop, on the exam's own first line (abc -> abc 294&), and shows its trap: the official
solution declares `char c` and compares it to EOF (the bank's note says so too); the video's code uses `int c`.
Avoided on purpose: every C03 quiz case (the 8 characters / 4 lines of a, bb, empty line, c; strlen of "ab\\n";
fgets(buf, 4, f) on abcdefgh; the `line[len - 1] = '\\0'` fill-in: the video removes the newline with strcspn, the
plan's form, so the fill-in's answer is not shown). The int-vs-char rule is the lesson's own rule, taught as a rule.
Worked examples: counting the lines of hi / yo / wow with fgetc (3), and fgets of wow into char line[8] + strcspn.
Every value is computed in Python and checked by running the C on real files with clang when it is here.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_files_strings as fs
from w_code import cc

# ---------------------------------------------------------------- data (verified)
F1 = "hi\nyo\nwow\n"
LINES1 = F1.count("\n")
NL_POS = [i for i, c in enumerate(F1) if c == "\n"]
assert LINES1 == 3 and NL_POS == [2, 5, 9] and len(F1) == 10
out, _ = fs.run({"t.txt": F1}, '    int ch, n = 0; FILE *f = fopen("t.txt", "r");\n'
                               "    while ((ch = fgetc(f)) != EOF) if (ch == '\\n') n++;\n    printf(\"%d\", n);")
assert out is None or out == "3"

BUF = list("wow") + ["\\n", "\\0"] + ["?"] * 3        # fgets(line, 8, f) on the line "wow"
CUT = "wow\n".find("\n")
assert CUT == 3 and len(BUF) == 8
out, _ = fs.run({"t.txt": "wow\n"}, '    char line[8]; FILE *f = fopen("t.txt", "r");\n    fgets(line, 8, f);\n'
                                    '    printf("%d ", (int)strcspn(line, "\\n")); line[strcspn(line, "\\n")] = 0;\n'
                                    '    printf("[%s]", line);')
assert out is None or out == "3 [wow]"
out, _ = fs.run({"t.txt": "ok"}, '    char line[8]; FILE *f = fopen("t.txt", "r");\n    fgets(line, 8, f);\n'
                                 '    line[strcspn(line, "\\n")] = 0; printf("[%s]", line);')
assert out is None or out == "[ok]"                  # no '\n' at the end: strcspn = strlen, nothing is cut

# exam 19B-B-Q1
Q = BANK["19B-B-Q1"]
assert "correctId" not in Q and "char c;" in Q["solution"] and 'fprintf(out, " %d%c\\n", sum, sum%128);' in Q["solution"]
IN = ["abc", "3+2+1=6", "A"]
OUT = [f"{s} {sum(map(ord, s))}{chr(sum(map(ord, s)) % 128)}" for s in IN]
assert OUT == ["abc 294&", "3+2+1=6 351_", "A 65A"] and all(o in Q["question"] for o in OUT)
S_TRACE = [0, 97, 195, 294]
assert [sum(map(ord, "abc"[:k])) for k in range(4)] == S_TRACE and 294 % 128 == 38 and chr(38) == "&"
EX_FN = r"""void add_controls_in_file_rows(char *infile, char *outfile)
{
    int sum = 0;
    int c;
    FILE *in = fopen(infile, "r"), *out = fopen(outfile, "w");
    if (!in || !out) exit(1);
    while ((c = fgetc(in)) != EOF)
        if (c != '\n') { fputc(c, out); sum += c; }
        else { fprintf(out, " %d%c\n", sum, sum % 128); sum = 0; }
    fclose(in); fclose(out);
}"""
out, files = fs.run({"in.txt": "\n".join(IN) + "\n"}, '    add_controls_in_file_rows("in.txt", "out.txt");',
                    pre=EX_FN, out_names=["out.txt"])
assert files is None or files["out.txt"].replace(b"\r\n", b"\n").decode() == "\n".join(OUT) + "\n"

# ---------------------------------------------------------------- stage pieces
COUNT = """int ch, n = 0;
while ((ch = fgetc(f)) != EOF)
    if (ch == '\\n')
        n++;"""
LINE = """char line[8];
while (fgets(line, 8, f) != NULL)
{
    line[strcspn(line, "\\n")] = '\\0';
    puts(line);
}"""
EXAM = """int sum = 0, c;
while ((c = fgetc(in)) != EOF)
    if (c != '\\n')
    {
        fputc(c, out);
        sum += c;
    }
    else
    {
        fprintf(out, " %d%c\\n", sum, sum % 128);
        sum = 0;
    }"""

FGETC, FGETS, EOF_, NUL, INT, CHAR = "אֶף גֶט סִי", "אֶף גֶטְס", "אִי אוֹ אֶף", "נָאל", "אִינְט", "צָ'אר"
STRCSPN, NL, Z = "סְטְר סִי אֶס פִּי אֶן", "תו שורה חדשה", "לוכסן אפס"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נקרא קובץ טקסט תו אחר תו, ואחר כך שורה אחר שורה."),
    P("נראה איך מסירים את תו השורה החדשה, ונפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">F03 · קבצים ומחרוזות</div><h1>תו אחר תו ושורה אחר שורה</h1>'
         '<p>לקרוא קובץ בתווים עם fgetc ובשורות עם fgets, ולהסיר את תו השורה החדשה.</p>', layout="title")

chars = Scene("fgetc", "תו אחר תו", [
    P(f"{cc('fgetc')} מחזירה את התו הבא בקובץ, ומקדמת את הסמן בתו אחד.",
      say=f"{FGETC} מחזירה את התו הבא בקובץ, ומקדמת את הסמן בתו אחד.", do=show("c-wrap", "c-f")),
    P(f"וכשהקובץ נגמר, היא מחזירה {cc('EOF')}: ערך שאינו אף תו.",
      say=f"וכשהקובץ נגמר, היא מחזירה {EOF_}: ערך שאינו אף תו.", do=show("c-f-r10")),
    P(f"לכן שומרים ב-{cc('int')} ולא ב-{cc('char')}: רק ב-{cc('int')} יש מקום לכל תו וגם ל-{cc('EOF')}.",
      say=f"לכן שומרים את התוצאה ב{INT}, ולא ב{CHAR}. רק ב{INT} יש מקום לכל התווים וגם ל{EOF_}.",
      do=hide("c-f-r10") + show("c-code-h1", "c-r1")),
    P("ובתנאי, הסוגריים סביב ההשמה חובה: קודם שומרים את התו, ורק אז משווים.",
      do=hide("c-code-h1") + show("c-code-h2")),
    P("דוגמה: נספור שורות. בקובץ שלוש שורות: היי, יוֹ, וּוָואוּ, וכל אחת מסתיימת בתו שורה חדשה.",
      say="דוגמה: נספור שורות. בקובץ שלוש שורות: הַיי, יוֹ, ווָאוּ, וכל אחת מסתיימת בתו שורה חדשה.",
      do=hide("c-code-h2") + show("c-f-p0", "c-n-v0")),
    P(f"שימו לב: בעיני {cc('fgetc')}, תו שורה חדשה הוא תו רגיל, בדיוק כמו אות.",
      say=f"שימו לב: בעיני {FGETC}, תו שורה חדשה הוא תו רגיל, בדיוק כמו אות.", do=show("c-f-r2", "c-f-r5", "c-f-r9")),
    P("לכן סופרים שורות פשוט כך: מונים כמה פעמים קראנו אותו.", do=hide("c-f-r2", "c-f-r5", "c-f-r9") + show("c-code-h3")),
    P("הסמן עובר תו אחרי תו. אחרי השורה הראשונה המונה הוא אחת.",
      do=hide("c-f-p0", "c-n-v0") + show("c-f-p3", "c-f-d0", "c-f-d1", "c-f-d2", "c-n-v1")),
    P("אחרי השנייה שתיים, ואחרי השלישית שלוש.",
      do=hide("c-f-p3", "c-n-v1") + show("c-f-p10", *[f"c-f-d{k}" for k in range(3, 10)], "c-n-v3")),
    P(f"והקריאה הבאה מחזירה {cc('EOF')}. הלולאה נגמרת, ויש בקובץ שלוש שורות.",
      say=f"והקריאה הבאה מחזירה {EOF_}. הלולאה נגמרת, ויש בקובץ שלוש שורות.", do=hide("c-code-h3"), hold=0.4),
], stage='<div class="fs-stack">' + f'<div id="c-wrap" class="h">{wc.code("c-code", COUNT, size=36)}</div>'
         + f'<div id="c-f" class="h">{fs.cells("c-f", F1, eof=True, size=62)}</div>'
         + fs.var("c-n", "n", ["0", "1", "2", "3"]) + '</div>',
   panel=st.card("c-r1", "rule", f"🔑 {cc('int ch')}: תו, או {cc('EOF')} שאינו תו"))

lines = Scene("fgets", "שורה אחר שורה", [
    P(f"לקריאה של שורה שלמה יש את {cc('fgets')}. היא מקבלת מערך, את הגודל שלו, ואת הקובץ.",
      say=f"לקריאה של שורה שלמה יש את {FGETS}. היא מקבלת מערך, את הגודל שלו, ואת הקובץ.", do=show("l-wrap", "l-code-h2")),
    P("היא קוראת עד סוף השורה, אבל לא יותר מגודל המערך פחות אחת. התא האחרון שמור לסימן הסוף.",
      do=show("l-c1")),
    P(f"ובסוף הקובץ היא מחזירה {cc('NULL')}. לכן היא יכולה לשמש ישר כתנאי הלולאה.",
      say=f"ובסוף הקובץ היא מחזירה {NUL}. לכן היא יכולה לשמש ישר כתנאי הלולאה.", do=show("l-c2")),
    P("נקרא את השורה וָואוּ. שלוש האותיות נכנסות למערך.", say="נקרא את השורה ווָאוּ. שלוש האותיות נכנסות למערך.",
      do=hide("l-code-h2") + show("l-a")),
    P(f"אבל {cc('fgets')} שומרת גם את {cc(chr(92) + 'n')} שבסוף השורה, ורק אחריו מוסיפה {cc(chr(92) + '0')}.",
      say=f"אבל {FGETS} שומרת גם את {NL} שבסוף השורה, ורק אחריו מוסיפה {Z}.", do=show("l-a-r3", "l-a-r4")),
    P("וזה מפריע: אם נשווה את השורה למילה, או נדפיס אחריה משהו, תו השורה החדשה יהיה שם.",
      do=hide("l-a-r4") + show("l-t")),
    P(f"מסירים אותו בשורה אחת. {cc('strcspn')} מחזירה את המקום של ה-{cc(chr(92) + 'n')} הראשון במחרוזת: כאן שלוש.",
      say=f"מסירים אותו בשורה אחת. {STRCSPN} מחזירה את המקום של {NL} הראשון במחרוזת: כאן שלוש.", do=show("l-code-h4")),
    P(f"ובמקום הזה שמים {cc(chr(92) + '0')}. המחרוזת נגמרת עכשיו אחרי וָואוּ.",
      say=f"ובמקום הזה שמים {Z}. המחרוזת נגמרת עכשיו אחרי ווָאוּ.", do=hide("l-a", "l-a-r3") + show("l-b", "l-b-r3")),
    P(f"ואם בשורה האחרונה אין {cc(chr(92) + 'n')}? אז {cc('strcspn')} מחזירה את האורך, ושם כבר יש סימן סוף. שום דבר לא נמחק.",
      say=f"ואם בשורה האחרונה אין {NL}? אז {STRCSPN} מחזירה את האורך, ושם כבר יש סימן סוף. שום דבר לא נמחק.",
      do=show("l-r"), hold=0.4),
], stage='<div class="fs-stack">' + f'<div id="l-wrap" class="h">{wc.code("l-code", LINE, size=32)}</div>'
         + '<div class="swap" style="--swap-h:130px;width:1000px">'
         + f'<div id="l-a" class="h">{fs.cells("l-a", BUF, label="line", size=66)}</div>'
         + f'<div id="l-b" class="h">{fs.cells("l-b", list("wow") + ["\\0", "\\0"] + ["?"] * 3, label="line", size=66)}</div>'
         + '</div></div>',
   panel=st.card("l-c1", "plain", f"{cc('fgets(line, 8, f)')}: עד סוף השורה, לכל היותר 7 תווים")
         + st.card("l-c2", "rule", f"🔑 בסוף הקובץ: {cc('NULL')}")
         + st.card("l-t", "trap", f"⚠️ {cc('fgets')} משאירה את {cc(chr(39) + chr(92) + 'n' + chr(39))} במחרוזת")
         + st.card("l-r", "rule", f"🔑 {cc('line[strcspn(line, ' + chr(34) + chr(92) + 'n' + chr(34) + ')] = 0;')}"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מעתיקים קובץ טקסט לקובץ חדש, ובסוף כל שורה מוסיפים מספר ביקורת ותו ביקורת.", do=show("e-in")),
    P("מספר הביקורת הוא סכום קודי האַסְקִי של תווי השורה, בלי תו השורה החדשה.", do=show("e-c1")),
    P("ותו הביקורת הוא התו שהקוד שלו הוא שארית החלוקה של הסכום במאה עשרים ושמונה.", do=show("e-c2")),
    P(f"בפתרון הרשמי קוראים תו אחר תו עם {cc('fgetc')}. כל תו רגיל נכתב לפלט ונוסף לסכום.",
      say=f"בפתרון הרשמי קוראים תו אחר תו עם {FGETC}. כל תו רגיל נכתב לפלט ונוסף לסכום.",
      do=show("e-wrap", "e-code-h3", "e-code-h5", "e-code-h6", "e-in-h0")),
    P("בשורה הראשונה: אֵיי, שקוד האַסְקִי שלו תשעים ושבע. אחריו בִּי, תשעים ושמונה. הסכום מאה תשעים וחמש.",
      do=show("e-s-v2")),
    P("ואחרי סִי, תשעים ותשע, הסכום מאתיים תשעים וארבע.", do=hide("e-s-v2") + show("e-s-v3")),
    P(f"עכשיו מגיע {cc(chr(92) + 'n')}. הוא לא נכתב כתו רגיל. במקומו כותבים רווח, את הסכום ואת תו הביקורת.",
      say="עכשיו מגיע תו שורה חדשה. הוא לא נכתב כתו רגיל. במקומו כותבים רווח, את הסכום ואת תו הביקורת.",
      do=hide("e-code-h3", "e-code-h5", "e-code-h6") + show("e-code-h10")),
    P("מאתיים תשעים וארבע, מודולו מאה עשרים ושמונה, הוא שלושים ושמונה: הקוד של התו אמפרסנד.", do=show("e-c3")),
    P("ואז כותבים ירידת שורה, ומאפסים את הסכום לשורה הבאה. בפלט: אֵיי בִּי סִי, רווח, מאתיים תשעים וארבע ואמפרסנד.",
      do=hide("e-code-h10", "e-s-v3") + show("e-code-h11", "e-s-v0", "e-out"), hold=0.3),
    P(f"והמלכודת: בפתרון הרשמי המשתנה מוגדר {cc('char c')}, ומושווה ל-{cc('EOF')}.",
      say=f"והמלכודת: בפתרון הרשמי המשתנה מוגדר {CHAR} סִי, ומושווה ל{EOF_}.", do=hide("e-code-h11") + show("e-t")),
    P(f"במערכת שבה {cc('char')} בלי סימן, ההשוואה לעולם לא מתקיימת, והלולאה לא נגמרת. לכן כאן הוא {cc('int')}.",
      say=f"במערכת שבה {CHAR} בלי סימן, ההשוואה לעולם לא מתקיימת, והלולאה לא נגמרת. לכן כאן הוא {INT}.",
      do=show("e-code-h1"), hold=0.4),
], stage='<div class="fs-stack">' + f'<div id="e-wrap" class="h">{wc.code("e-code", EXAM, size=25)}</div>'
         + '<div class="fs-row">' + fs.textfile("e-in", IN, name="infile", size=28, hidden_box=True)
         + fs.var("e-s", "sum", ["0", "97", "195", "294"])
         + fs.textfile("e-out", OUT[:1], name="outfile", size=28, hidden_box=True) + '</div></div>',
   panel=f'<div class="qstem"><span class="qid">{Q["id"]}</span>העתיקו את השורות, והוסיפו בסוף כל שורה '
         'רווח, מספר ביקורת ותו ביקורת.</div>'
         + st.card("e-c1", "plain", "מספר: סכום קודי ASCII של השורה")
         + st.card("e-c2", "plain", f"תו: הקוד {cc('sum % 128')}")
         + st.card("e-c3", "ex", f"{cc('294 % 128 = 38')} ← {cc('&')}")
         + st.card("e-t", "trap", f"⚠️ {cc('char c')} מול {cc('EOF')}: לולאה אינסופית"))

recap = Scene("recap", "סיכום", [
    P(f"לסיכום: {cc('fgetc')} מחזירה תו, או {cc('EOF')} בסוף. שומרים ב-{cc('int')}, עם סוגריים סביב ההשמה.",
      say=f"לסיכום: {FGETC} מחזירה תו, או {EOF_} בסוף. שומרים ב{INT}, עם סוגריים סביב ההשמה.", do=show("r-1")),
    P(f"{cc('fgets')} קוראת שורה כולל תו השורה החדשה, ומחזירה {cc('NULL')} בסוף.",
      say=f"{FGETS} קוראת שורה כולל תו השורה החדשה, ומחזירה {NUL} בסוף.", do=show("r-2")),
    P(f"מסירים את תו השורה החדשה עם {cc('strcspn')}.", say=f"מסירים את תו השורה החדשה עם {STRCSPN}.", do=show("r-3")),
    P("ותו שורה חדשה הוא תו רגיל: סופרים אותו כדי לספור שורות. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=wc.code("r-code", COUNT, size=40),
   panel=st.card("r-1", "rule", f"🔑 {cc('while ((ch = fgetc(f)) != EOF)')}")
         + st.card("r-2", "rule", f"🔑 {cc('while (fgets(line, n, f))')}")
         + st.card("r-3", "rule", f"🔑 {cc('line[strcspn(line, ' + chr(34) + chr(92) + 'n' + chr(34) + ')] = 0;')}")
         + st.card("r-4", "plain", "שורות = מספר תווי השורה החדשה"))

VIDEO = Video("F03", "files_strings", "תו אחר תו ושורה אחר שורה", [title, chars, lines, exam, recap],
              bank={"19B-B-Q1": None})
