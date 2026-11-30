# -*- coding: utf-8 -*-
"""F07 · תבניות מהמבחן: מילה שלמה, סינון שורות, טקסט לבינארי — video script (build: tools/video/vid.py F07).

Source: courses/files_strings/C07.js (lesson + goal). Exam anchor: 19S-B-Q1 (split the lines of a text file into two
output files by checking a check number, without helper strings or arrays), an open question no guided quiz uses.
The video solves it with ftell/fseek bookmarks, on the exam's own example. The official solution advances with
start_row = end_row + 2, which assumes a two-byte line end (CRLF, as the bank's note says); the video's version jumps
only to positions ftell returned, and says why.
Avoided on purpose: the three C07 patterns are each a boss quiz item here (25B-A-Q3 whole word, 24B-B-Q3 filter
lines with unique letters and reversed lines, 25B-B-Q3 text to binary records), so the video names the patterns only
and shows none of their code; also every C07 quiz case (live lives alive live; %9s on 1234567890123; Table/Alisa/
ab#c/Noon; the 4 lines with length > 3; sizeof(c.id); the copy-lines order). Worked example with new data: a
generic line filter that drops comment lines starting with '#' from a small config file.
Every value is computed in Python and checked by running the C on real files with clang when it is here.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_files_strings as fs
from w_code import cc

# ---------------------------------------------------------------- data (verified)
CFG = ["# setup", "size 4", "#old", "mode on"]
KEEP = [l for l in CFG if not l.startswith("#")]
assert KEEP == ["size 4", "mode on"]
FILTER = """char line[102];
while (fgets(line, 102, in) != NULL)
{
    line[strcspn(line, "\\n")] = '\\0';
    if (line[0] != '#')
        fprintf(out, "%s\\n", line);
}"""
out, files = fs.run({"cfg.txt": "\n".join(CFG) + "\n"},
                    '    FILE *in = fopen("cfg.txt", "r"), *out = fopen("clean.txt", "w");\n'
                    + "\n".join("    " + l for l in FILTER.split("\n")) + "\n    fclose(in); fclose(out);",
                    out_names=["clean.txt"])
assert files is None or files["clean.txt"].replace(b"\r\n", b"\n").decode() == "\n".join(KEEP) + "\n"

# exam 19S-B-Q1
Q = BANK["19S-B-Q1"]
SOL = Q["solution"]
assert "correctId" not in Q and "start_row = end_row + 2;" in SOL and "לא להשתמש במחרוזות ומערכי עזר" in Q["question"]
IN = ["abc 294", "3+2+1=6 352", "A 65"]
assert all(l in Q["question"] for l in IN)
CHK = [(l.split()[0], sum(map(ord, l.split()[0])), int(l.split()[1])) for l in IN]
TRUE = [w for w, s, c in CHK if s == c]
FALSE = [w for w, s, c in CHK if s != c]
assert TRUE == ["abc", "A"] and FALSE == ["3+2+1=6"] and CHK[1][1:] == (351, 352)
EX_FN = r"""void split_rows(char *infile, char *outfile_true, char *outfile_false, int *true_rows, int *false_rows)
{
    int c, sum = 0, control;
    long start, next;
    FILE *in = fopen(infile, "r"), *out_t = fopen(outfile_true, "w"), *out_f = fopen(outfile_false, "w"), *out;
    if (!in || !out_t || !out_f) exit(1);
    *true_rows = *false_rows = 0;
    start = ftell(in);
    while ((c = fgetc(in)) != EOF)
        if (c != ' ')
            sum += c;
        else
        {
            fscanf(in, "%d", &control);
            fgetc(in);
            next = ftell(in);
            fseek(in, start, SEEK_SET);
            if (control == sum) { out = out_t; (*true_rows)++; }
            else { out = out_f; (*false_rows)++; }
            while ((c = fgetc(in)) != ' ')
                fputc(c, out);
            fputc('\n', out);
            fseek(in, next, SEEK_SET);
            start = next;
            sum = 0;
        }
    fclose(in); fclose(out_t); fclose(out_f);
}"""
for nl in ("\r\n", "\n"):     # CRLF (the exam's Windows files) and LF: no "+ 2" anywhere
    src = EX_FN if nl == "\r\n" else EX_FN.replace('fopen(infile, "r")', 'fopen(infile, "rb")')
    out, files = fs.run({"in.txt": nl.join(IN) + nl},
                        '    int t, f; split_rows("in.txt", "t.txt", "f.txt", &t, &f); printf("%d %d", t, f);',
                        pre=src, out_names=["t.txt", "f.txt"])
    assert out is None or (out == "2 1" and files["t.txt"].replace(b"\r\n", b"\n") == b"abc\nA\n"
                           and files["f.txt"].replace(b"\r\n", b"\n") == b"3+2+1=6\n")

# ---------------------------------------------------------------- stage pieces
EXAM = """start = ftell(in);
while ((c = fgetc(in)) != EOF)
    if (c != ' ')
        sum += c;
    else
    {
        fscanf(in, "%d", &control);
        fgetc(in);                     /* '\\n' */
        next = ftell(in);
        fseek(in, start, SEEK_SET);
        out = (control == sum) ? out_t : out_f;
        while ((c = fgetc(in)) != ' ')
            fputc(c, out);
        fputc('\\n', out);
        fseek(in, next, SEEK_SET);
        start = next;  sum = 0;
    }"""

FGETS, FGETC, FTELL, FSEEK, STRCSPN = "אֶף גֶטְס", "אֶף גֶט סִי", "אֶף טֶל", "אֶף סִיק", "סְטְר סִי אֶס פִּי אֶן"
FPRINTF, STRCMP, FSCANF = "אֶף פְּרִינְט אֶף", "סְטְר קוֹמְפֵּר", "אֶף סְקַאן אֶף"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את התבניות שחוזרות בשאלות הקבצים במבחנים, ונבנה אחת מהן צעד אחר צעד."),
    P("ובסוף נפתור שאלה ממבחן שאוסרת מערכי עזר, ולכן מחייבת לחזור אחורה בקובץ.", hold=0.4),
], stage='<div class="kicker">F07 · קבצים ומחרוזות</div><h1>תבניות מהמבחן</h1>'
         '<p>מילה שלמה, סינון שורות לקובץ חדש, וטקסט לרשומות בינאריות.</p>', layout="title")

idea = Scene("idea", "שלוש תבניות", [
    P("שלוש תבניות חוזרות שוב ושוב בשאלות הקבצים.", do=show("i-0")),
    P(f"הראשונה: לספור מופעים של מילה שלמה. קוראים מילה אחר מילה, ומשווים בשוויון מלא, עם {cc('strcmp')}.",
      say=f"הראשונה: לספור מופעים של מילה שלמה. קוראים מילה אחר מילה, ומשווים בשוויון מלא, עם {STRCMP}.",
      do=show("i-1")),
    P("השנייה: לסנן שורות לקובץ חדש. קוראים שורה, מורידים את תו השורה החדשה, בודקים תנאי, וכותבים.",
      do=show("i-2")),
    P(f"והשלישית: מטקסט לרשומות. קוראים שדות עם {cc('fscanf')}, וכותבים כל רשומה שלמה לקובץ בינארי.",
      say=f"והשלישית: מטקסט לרשומות. קוראים שדות עם {FSCANF}, וכותבים כל רשומה שלמה לקובץ בינארי.", do=show("i-3")),
    P("בכל אחת מהן: בודקים שהקבצים נפתחו, וסוגרים את כולם בסוף. נבנה עכשיו את השנייה.", do=show("i-4"), hold=0.3),
], stage='<div class="fs-stack">' + st.card("i-0", "plain", "<b>שלוש תבניות חוזרות</b>")
         + st.card("i-1", "ex", f"1. מילה שלמה: {cc('%100s')} + {cc('strcmp(...) == 0')}")
         + st.card("i-2", "ex", f"2. סינון שורות: {cc('fgets')} + הסרת {cc(chr(39) + chr(92) + 'n' + chr(39))} + תנאי + {cc(chr(34) + '%s' + chr(92) + 'n' + chr(34))}")
         + st.card("i-3", "ex", f"3. טקסט לבינארי: {cc('fscanf')} + {cc('fwrite')} של רשומה שלמה")
         + '</div>',
   panel=st.card("i-4", "rule", f"🔑 בודקים כל {cc('fopen')}, וסוגרים כל קובץ"))

filt = Scene("filter", "סינון שורות", [
    P("דוגמה: קובץ הגדרות. שורה שמתחילה בסולמית היא הערה, ורוצים קובץ חדש בלי ההערות.", do=show("f-in")),
    P(f"קוראים שורה עם {cc('fgets')}. המערך בגודל מאה ושתיים: מאה תווים לשורה, אחד לתו השורה החדשה, ואחד לסימן הסוף.",
      say=f"קוראים שורה עם {FGETS}. המערך בגודל מאה ושתיים: מאה תווים לשורה, אחד לתו השורה החדשה, ואחד לסימן הסוף.",
      do=show("f-wrap", "f-code-h1", "f-code-h2")),
    P(f"מורידים את תו השורה החדשה עם {cc('strcspn')}, לפני כל בדיקה.",
      say=f"מורידים את תו השורה החדשה עם {STRCSPN}, לפני כל בדיקה.", do=hide("f-code-h1", "f-code-h2") + show("f-code-h4")),
    P("התנאי: התו הראשון אינו סולמית. השורה הראשונה היא הערה, ומדלגים עליה.",
      do=hide("f-code-h4") + show("f-code-h5", "f-in-h0", "f-in-m0")),
    P(f"השורה סַייז ארבע עוברת. כותבים אותה עם {cc('fprintf')}, ומחזירים את תו השורה החדשה בתבנית.",
      say=f"השורה סַייז ארבע עוברת. כותבים אותה עם {FPRINTF}, ומחזירים את תו השורה החדשה בתבנית.",
      do=hide("f-in-h0", "f-code-h5") + show("f-in-h1", "f-in-m1", "f-code-h6", "f-out", "f-out-l0")),
    P("ההערה הבאה נופלת, ומוֹד אוֹן עוברת. בקובץ החדש שתי שורות.",
      do=hide("f-in-h1") + show("f-in-m2", "f-in-m3", "f-out-l1")),
    P(f"שימו לב: בלי ההסרה, {cc(chr(92) + 'n')} היה נשאר בשורה, ובכתיבה עם {cc(chr(92) + 'n')} נוסף היו נוצרות שורות ריקות.",
      say="שימו לב: בלי ההסרה, תו השורה החדשה היה נשאר בשורה, ובכתיבה עם תו שורה חדשה נוסף היו נוצרות שורות ריקות.",
      do=hide("f-code-h6") + show("f-t"), hold=0.4),
], stage='<div class="fs-stack">' + f'<div id="f-wrap" class="h">{wc.code("f-code", FILTER, size=28)}</div>'
         + '<div class="fs-row">'
         + fs.textfile("f-in", CFG, name="config.txt", size=28, marks={0: "✗", 1: "✓", 2: "✗", 3: "✓"}, hidden_box=True)
         + fs.textfile("f-out", KEEP, name="clean.txt", size=28, hidden=(0, 1), hidden_box=True) + '</div></div>',
   panel=st.card("f-t", "trap", f"⚠️ מסירים את {cc(chr(39) + chr(92) + 'n' + chr(39))} לפני הבדיקה, וכותבים אותו מחדש"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: בכל שורה מילה, רווח, ומספר ביקורת: סכום קודי האַסְקִי של תווי המילה.", do=show("e-in")),
    P("שורה שהמספר בה נכון עוברת לקובץ אחד, ושורה שגויה לקובץ אחר. בלי המספר, ובלי מחרוזות ומערכי עזר.", do=show("e-c0")),
    P("הבעיה: את הסכום יודעים רק בסוף המילה. אז כבר עברנו אותה, ואין מערך ששמר אותה.", hold=0.3),
    P(f"הפתרון: סימנייה. בתחילת כל שורה שומרים את המקום עם {cc('ftell')}.",
      say=f"הפתרון: סימנייה. בתחילת כל שורה שומרים את המקום עם {FTELL}.", do=show("e-wrap", "e-code-h1", "e-in-h0")),
    P("קוראים תו אחר תו ומסכמים: אֵיי, בִּי, סִי. הסכום מאתיים תשעים וארבע.",
      do=hide("e-code-h1") + show("e-code-h3", "e-code-h4", "e-s-v1")),
    P(f"ברווח המילה נגמרה. קוראים את המספר עם {cc('fscanf')}: גם הוא מאתיים תשעים וארבע.",
      say=f"ברווח המילה נגמרה. קוראים את המספר עם {FSCANF}: גם הוא מאתיים תשעים וארבע.",
      do=hide("e-code-h3", "e-code-h4") + show("e-code-h7")),
    P(f"קוראים גם את {cc(chr(92) + 'n')}, ושומרים סימנייה שנייה: תחילת השורה הבאה.",
      say="קוראים גם את תו השורה החדשה, ושומרים סימנייה שנייה: תחילת השורה הבאה.",
      do=hide("e-code-h7") + show("e-code-h8", "e-code-h9")),
    P(f"עכשיו {cc('fseek')} לסימנייה הראשונה, ומעתיקים את המילה עד הרווח. המספר נכון, אז לקובץ הנכונים.",
      say=f"עכשיו {FSEEK} לסימנייה הראשונה, ומעתיקים את המילה עד הרווח. המספר נכון, אז לקובץ הנכונים.",
      do=hide("e-code-h8", "e-code-h9") + show("e-code-h10", "e-code-h11", "e-code-h12", "e-code-h13", "e-t-l0", "e-in-m0")),
    P("וקופצים לסימנייה השנייה, לשורה הבאה, ומאפסים את הסכום.",
      do=hide("e-code-h10", "e-code-h11", "e-code-h12", "e-code-h13", "e-in-h0", "e-s-v1")
         + show("e-code-h15", "e-code-h16", "e-in-h1")),
    P("בשורה השנייה הסכום שלוש מאות חמישים ואחת, אבל המספר שלוש מאות חמישים ושתיים. היא הולכת לקובץ השגויים.",
      do=hide("e-code-h15", "e-code-h16") + show("e-s-v2", "e-f-l0", "e-in-m1")),
    P("ואֵיי, שקוד האַסְקִי שלו שישים וחמש, נכונה.", do=hide("e-in-h1", "e-s-v2") + show("e-in-h2", "e-t-l1", "e-in-m2")),
    P(f"המלכודת: הפתרון הרשמי מחשב את תחילת השורה הבאה כסוף השורה ועוד שתיים, ומניח שסוף שורה הוא שני תווים.",
      do=hide("e-in-h2") + show("e-tr")),
    P(f"זה נכון רק בקבצים של חלונות. קפיצה רק למקומות ש-{cc('ftell')} החזירה, לא מניחה כלום.",
      say=f"זה נכון רק בקבצים של חלונות. קפיצה רק למקומות ש{FTELL} החזירה, לא מניחה כלום.", hold=0.4),
], stage='<div class="fs-stack">' + f'<div id="e-wrap" class="h">{wc.code("e-code", EXAM, size=21)}</div>'
         + '<div class="fs-row">'
         + fs.textfile("e-in", IN, name="infile", size=24, marks={0: "✓", 1: "✗", 2: "✓"}, hidden_box=True)
         + fs.var("e-s", "sum", ["0", "294", "351"]) + '</div></div>',
   panel=f'<div class="qstem"><span class="qid">{Q["id"]}</span>פצלו את השורות לשני קבצים לפי נכונות מספר '
         'הביקורת, בלי מחרוזות ומערכי עזר.</div>'
         + st.card("e-c0", "plain", "שורה נכונה ← <code>outfile_true</code>, שגויה ← <code>outfile_false</code>")
         + '<div class="fs-row">' + fs.textfile("e-t", TRUE, name="true", size=24, hidden=(0, 1))
         + fs.textfile("e-f", FALSE, name="false", size=24, hidden=(0,)) + '</div>'
         + st.card("e-tr", "trap", f"⚠️ {cc('end_row + 2')} מניח סוף שורה של שני תווים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מילה שלמה, סינון שורות, וטקסט לבינארי. בכולן בודקים את הפתיחה, וסוגרים הכול.", do=show("r-1")),
    P("בסינון שורות: מורידים את תו השורה החדשה לפני הבדיקה, וכותבים אותו מחדש בכתיבה.", do=show("r-2")),
    P(f"וכשאסור מערך עזר: סימנייה עם {cc('ftell')}, וחזרה אליה עם {cc('fseek')}. בשלב הבא, שאלות מבחן מלאות.",
      say=f"וכשאסור מערך עזר: סימנייה עם {FTELL}, וחזרה אליה עם {FSEEK}. בשלב הבא, שאלות מבחן מלאות.",
      do=show("r-3"), hold=0.6),
], stage=wc.code("rc-code", FILTER, size=34),
   panel=st.card("r-1", "rule", "🔑 שלוש תבניות · בודקים פתיחה · סוגרים")
         + st.card("r-2", "rule", f"🔑 {cc('strcspn')} לפני התנאי, {cc(chr(34) + '%s' + chr(92) + 'n' + chr(34))} בכתיבה")
         + st.card("r-3", "rule", f"🔑 {cc('ftell')} שומר, {cc('fseek')} חוזר"))

VIDEO = Video("F07", "files_strings", "תבניות מהמבחן: מילה שלמה, סינון שורות, טקסט לבינארי",
              [title, idea, filt, exam, recap], bank={"19S-B-Q1": None})
