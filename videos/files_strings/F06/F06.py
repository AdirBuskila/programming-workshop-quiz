# -*- coding: utf-8 -*-
"""F06 · מיקום בקובץ: ftell, fseek ו-rewind — video script (build: tools/video/vid.py F06).

Source: courses/files_strings/C06.js (lesson + goal). Exam anchor: 21B-A-Q3 (a 2-D array stored in a text file as
(value, count) pairs: count the rows, rewind, and for each row remember its start with ftell, sum the counts, allocate,
jump back with fseek and fill), an open question no guided quiz uses. The video solves the first pass and row 0 (the
example row 4 2 7 4 3 3 -> size 9), not the bank steps (S[3], A[1][6]).
The plan's anchor 21B-B-Q4d (& in fread/fwrite) has no ftell/fseek in it, so it was not used.
Avoided on purpose: every C06 quiz case (ABCDEFGH: ftell after 3 reads, SEEK_SET 2, SEEK_END size 8, SEEK_CUR after
two reads; the record-i offset MCQ: the video never shows the i * sizeof(rec) formula; the find-the-bug with
SEEK_END between two passes). The lesson's rules (rewind between two passes; in a text file, fseek only to a value
ftell returned) are taught as rules. Worked example with new data: LEMON-2025 read in "rb" (ftell 5, SEEK_CUR -3 ->
'M', SEEK_END -> 10), and 24 bytes / sizeof(reading) = 3 records (the F05 file).
Every value is computed in Python and checked by running the C on real files with clang when it is here. The exam's
official solution is run on a CRLF copy of the example file (its own note: it needs CRLF on Windows text mode).
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_code as wc
import w_files_strings as fs
from w_code import cc

# ---------------------------------------------------------------- data (verified)
F1 = "LEMON-2025"
POS1 = 5
BACK = POS1 - 3
assert len(F1) == 10 and F1[BACK] == "M" and F1[:POS1] == "LEMON"
out, _ = fs.run({"f.bin": F1}, '    FILE *f = fopen("f.bin", "rb"); int k;\n'
                               '    for (k = 0; k < 5; k++) fgetc(f);\n    printf("%ld ", ftell(f));\n'
                               '    fseek(f, -3, SEEK_CUR); printf("%c ", fgetc(f));\n'
                               '    fseek(f, 0, SEEK_END); printf("%ld ", ftell(f)); rewind(f); printf("%c", fgetc(f));')
assert out is None or out == "5 M 10 L"
NREC = 24 // 8
assert NREC == 3

# exam 21B-A-Q3
Q = BANK["21B-A-Q3"]
SOL = Q["solution"]
assert "correctId" not in Q and "start_row = ftell(fptr);" in SOL and "fseek(fptr, start_row, SEEK_SET);" in SOL \
    and "rewind(fptr);" in SOL
FILE_LINES = ["4 2 7 4 3 3", "2 6 1 2", "9 1 12 3", "3 2 18 5 0 2"]
assert all(l in Q["question"] for l in FILE_LINES)
ROWS = len(FILE_LINES)
A, S = [], []
for ln in FILE_LINES:
    t = list(map(int, ln.split()))
    row = [v for k in range(0, len(t), 2) for v in [t[k]] * t[k + 1]]
    A.append(row)
    S.append(len(row))
assert ROWS == 4 and S == [9, 8, 4, 9] and A[0] == [4, 4, 7, 7, 7, 7, 3, 3, 3]
S0_TRACE = [0, 2, 6, 9]
FN = SOL.split("```c")[1].split("```")[0]
out, _ = fs.run({"seq.txt": "\r\n".join(FILE_LINES) + "\r\n"},
                '    int *S, rows, i, j; int **A = file_to_sequences_in_rows("seq.txt", &S, &rows);\n'
                '    printf("%d |", rows); for (i = 0; i < rows; i++) { printf(" %d:", S[i]);\n'
                '    for (j = 0; j < S[i]; j++) printf(" %d", A[i][j]); }', pre=FN)
assert out is None or out == f"{ROWS} |" + "".join(f" {S[i]}: " + " ".join(map(str, A[i])) for i in range(ROWS))

# ---------------------------------------------------------------- stage pieces
SEEK = """for (k = 0; k < 5; k++)
    fgetc(f);
printf("%ld", ftell(f));     /* 5 */
fseek(f, -3, SEEK_CUR);
fseek(f, 0, SEEK_END);"""
EXAM = """rewind(fptr);
for (i = 0; i < *rows; i++)
{
    start_row = ftell(fptr);
    do {
        fscanf(fptr, "%d%d", &num, &size);
        (*S)[i] += size;
    } while ((ch = fgetc(fptr)) != '\\n');
    A[i] = (int *)calloc((*S)[i], sizeof(int));
    fseek(fptr, start_row, SEEK_SET);
    /* second scan of the row: fill A[i] */
}"""

FTELL, FSEEK, REWIND, FGETC = "אֶף טֶל", "אֶף סִיק", "רִיוַוינְד", "אֶף גֶט סִי"
SSET, SCUR, SEND, RB = "סִיק סֶט", "סִיק קֶרְר", "סִיק אֶנְד", "אָר בִּי"
START = "סְטַארְט רוֹאוּ"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לשאול איפה אנחנו בקובץ, לקפוץ למקום אחר, ולחזור להתחלה."),
    P("ובסוף נפתור שאלה ממבחן שקוראת כל שורה פעמיים, בעזרת קפיצה אחורה.", hold=0.4),
], stage='<div class="kicker">F06 · קבצים ומחרוזות</div><h1>מיקום בקובץ: ftell, fseek ו-rewind</h1>'
         '<p>לדעת איפה הסמן, לקפוץ, לחזור להתחלה ולחשב גודל קובץ.</p>', layout="title")

cursor = Scene("cursor", "הסמן", [
    P("לכל קובץ פתוח יש סמן: המקום הבא שממנו נקרא, בבתים מתחילת הקובץ. הבית הראשון הוא במקום אפס.",
      do=show("c-f", "c-f-p0")),
    P("כל קריאה מקדמת אותו. אחרי חמש קריאות של תו, נקראה המילה לֶמוֹן, והסמן במקום חמש.",
      do=hide("c-f-p0") + show("c-f-p5", *[f"c-f-d{k}" for k in range(5)], "c-code-h1", "c-code-h2")),
    P(f"{cc('ftell')} מחזירה את המקום הזה: חמש.", say=f"{FTELL} מחזירה את המקום הזה: חמש.",
      do=hide("c-code-h1", "c-code-h2") + show("c-code-h3", "c-c1")),
    P(f"{cc('fseek')} מזיזה את הסמן. היא מקבלת קובץ, כמה לזוז, וממה למדוד.",
      say=f"{FSEEK} מזיזה את הסמן. היא מקבלת קובץ, כמה לזוז, וממה למדוד.", do=hide("c-code-h3") + show("c-c2")),
    P(f"{cc('SEEK_SET')} מודד מההתחלה, {cc('SEEK_CUR')} מהמקום הנוכחי, ו-{cc('SEEK_END')} מהסוף.",
      say=f"{SSET} מודד מההתחלה, {SCUR} מהמקום הנוכחי, ו{SEND} מהסוף.", do=show("c-c3")),
    P("כאן מינוס שלוש מהמקום הנוכחי: מחמש לשתיים. הקריאה הבאה תחזיר אֶם.",
      do=hide("c-f-p5") + show("c-code-h4", "c-f-p2", "c-f-r2")),
    P(f"ואפס מהסוף מעמיד את הסמן אחרי התו האחרון. עכשיו {cc('ftell')} מחזירה עשר: גודל הקובץ בבתים.",
      say=f"ואפס מהסוף מעמיד את הסמן אחרי התו האחרון. עכשיו {FTELL} מחזירה עשר: גודל הקובץ בבתים.",
      do=hide("c-code-h4", "c-f-p2", "c-f-r2") + show("c-code-h5", "c-f-p10", "c-c4")),
    P("ובקובץ של רשומות, הגודל חלקי גודל רשומה הוא מספר הרשומות. עשרים וארבעה בתים, רשומות של שמונה: שלוש רשומות.",
      do=show("c-c5")),
    P(f"ו-{cc('rewind')} מחזירה את הסמן להתחלה, למקום אפס.", say=f"ו{REWIND} מחזירה את הסמן להתחלה, למקום אפס.",
      do=hide("c-code-h5", "c-f-p10") + show("c-f-p0", "c-c6"), hold=0.4),
], stage='<div class="fs-stack">' + wc.code("c-code", SEEK, size=32)
         + f'<div id="c-f" class="h">{fs.cells("c-f", F1, eof=True, size=66)}</div></div>',
   panel=st.card("c-c1", "plain", f"{cc('ftell(f)')}: המקום, מאפס")
         + st.card("c-c2", "plain", f"{cc('fseek(f, offset, origin)')}")
         + st.card("c-c3", "ex", f"{cc('SEEK_SET')} · {cc('SEEK_CUR')} · {cc('SEEK_END')}")
         + st.card("c-c4", "rule", f"🔑 גודל: {cc('SEEK_END')} ואז {cc('ftell')}")
         + st.card("c-c5", "ex", f"{cc('24 / sizeof(reading)')} = 3 רשומות")
         + st.card("c-c6", "plain", f"{cc('rewind(f)')}: חזרה למקום 0"))

text = Scene("text", "בקובץ טקסט", [
    P(f"הדוגמה הזו נפתחה כבינארית, עם {cc('rb')}. שם כל בית הוא מקום, והחשבון מדויק.",
      say=f"הדוגמה הזו נפתחה כבינארית, עם {RB}. שם כל בית הוא מקום, והחשבון מדויק.", do=show("t-c1")),
    P("בקובץ טקסט, סוף שורה יכול לתפוס בדיסק שני בתים, ואז חשבון של מקומות כבר לא אמין.", do=show("t-c2")),
    P(f"אבל שימוש אחד בטוח תמיד: לשמור את מה ש-{cc('ftell')} החזירה, ואחר כך לקפוץ בדיוק לשם, מההתחלה.",
      say=f"אבל שימוש אחד בטוח תמיד: לשמור את מה ש{FTELL} החזירה, ואחר כך לקפוץ בדיוק לשם, מההתחלה.",
      do=show("t-wrap")),
    P("זה כמו סימנייה בספר: שמים אותה, ממשיכים לקרוא, וחוזרים אליה כשצריך.", do=show("t-r"), hold=0.4),
], stage='<div class="fs-stack">' + st.card("t-c1", "ex", f"{cc(chr(34) + 'rb' + chr(34))}: כל בית הוא מקום, אפשר לחשב")
         + st.card("t-c2", "trap", "⚠️ קובץ טקסט: סוף שורה עשוי להיות שני בתים")
         + f'<div id="t-wrap" class="h">{wc.code("t-code", "long pos = ftell(f);    /* bookmark */" + chr(10) + "/* ... read on ... */" + chr(10) + "fseek(f, pos, SEEK_SET);", size=32)}</div>'
         + '</div>',
   panel=st.card("t-r", "rule", f"🔑 בטקסט: רק {cc('fseek')} עם {cc('pos')} מ-{cc('ftell')}"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מערך דו ממדי שמור בקובץ טקסט בצורה חסכונית. כל שורה בנויה מזוגות: ערך, וכמה פעמים הוא חוזר.",
      do=show("e-f")),
    P("בשורה הראשונה: ארבע פעמיים, שבע ארבע פעמים, ושלוש שלוש פעמים. צריך לשחזר מערך עם שורות באורכים שונים.",
      do=show("e-f-h0")),
    P("הבעיה: את אורך השורה יודעים רק בסוף השורה, ואת השורה צריך להקצות לפני שממלאים.", hold=0.3),
    P(f"המעבר הראשון בפתרון הרשמי סופר שורות עם {cc('fgetc')}: יש ארבעה תווי שורה חדשה, אז ארבע שורות.",
      say=f"המעבר הראשון בפתרון הרשמי סופר שורות עם {FGETC}: יש ארבעה תווי שורה חדשה, אז ארבע שורות.",
      do=hide("e-f-h0") + show("e-c1")),
    P(f"אחרי המעבר הסמן בסוף הקובץ, ולכן {cc('rewind')} מחזירה אותו להתחלה.",
      say=f"אחרי המעבר הסמן בסוף הקובץ, ולכן {REWIND} מחזירה אותו להתחלה.", do=show("e-wrap", "e-code-h1")),
    P(f"עכשיו, לפני כל שורה, שמים סימנייה: {cc('start_row')} מקבל את המקום הנוכחי.",
      say=f"עכשיו, לפני כל שורה, שמים סימנייה: {START} מקבל את המקום הנוכחי.",
      do=hide("e-code-h1") + show("e-code-h4", "e-f-h0")),
    P("סורקים את השורה בזוגות, ומסכמים רק את הכמויות: שתיים, ועוד ארבע, ועוד שלוש. תשע.",
      do=hide("e-code-h4") + show("e-code-h6", "e-code-h7", "e-s-v3")),
    P(f"אחרי כל זוג מציצים בתו אחד. רווח, ממשיכים. {cc(chr(92) + 'n')}, השורה נגמרה.",
      say="אחרי כל זוג מציצים בתו אחד. רווח, ממשיכים. תו שורה חדשה, השורה נגמרה.",
      do=hide("e-code-h6", "e-code-h7") + show("e-code-h8")),
    P("עכשיו יודעים את האורך, ומקצים שורה של תשעה מספרים.", do=hide("e-code-h8") + show("e-code-h9")),
    P(f"אבל הסמן כבר אחרי השורה. {cc('fseek')} לסימנייה, מההתחלה, מחזירה אותו לתחילת השורה.",
      say=f"אבל הסמן כבר אחרי השורה. {FSEEK} לסימנייה, מההתחלה, מחזירה אותו לתחילת השורה.",
      do=hide("e-code-h9") + show("e-code-h10")),
    P("ואז סורקים אותה שוב, והפעם כותבים: ארבע ארבע, ארבע פעמים שבע, ושלוש פעמים שלוש.",
      do=hide("e-code-h10") + show("e-a0-row")),
    P("המלכודת: לשכוח לשמור את המקום לפני הסריקה הראשונה. אחרי שהשורה נקראה, כבר אין לאן לחזור.",
      do=show("e-t"), hold=0.4),
], stage='<div class="fs-stack">' + fs.textfile("e-f", FILE_LINES, name="seq.txt", size=28, hidden_box=True)
         + f'<div id="e-wrap" class="h">{wc.code("e-code", EXAM, size=23)}</div></div>',
   panel=f'<div class="qstem"><span class="qid">{Q["id"]}</span>שחזרו מערך דו ממדי מקובץ טקסט של זוגות: '
         'ערך, וכמה פעמים הוא חוזר.</div>'
         + st.card("e-c1", "ex", "מעבר 1: ארבעה תווי <code>'\\n'</code> ← 4 שורות")
         + '<div class="fs-row">' + fs.var("e-s", "S[0]", [str(v) for v in S0_TRACE]) + '</div>'
         + f'<div id="e-a0-row" class="h">{fs.cells("e-a0r", [str(v) for v in A[0]], label="A[0]", size=52, idx=False)}</div>'
         + st.card("e-t", "trap", f"⚠️ בלי {cc('start_row = ftell(fptr)')} לפני הסריקה, אין לאן לחזור"))

recap = Scene("recap", "סיכום", [
    P(f"לסיכום: {cc('ftell')} מחזירה את מקום הסמן, ו-{cc('fseek')} מזיזה אותו: מההתחלה, מהמקום הנוכחי, או מהסוף.",
      say=f"לסיכום: {FTELL} מחזירה את מקום הסמן, ו{FSEEK} מזיזה אותו: מההתחלה, מהמקום הנוכחי, או מהסוף.", do=show("r-1")),
    P("גודל קובץ: קופצים לסוף ושואלים איפה הסמן.", do=show("r-2")),
    P(f"בין שני מעברים על הקובץ מחזירים את הסמן להתחלה עם {cc('rewind')}.",
      say=f"בין שני מעברים על הקובץ מחזירים את הסמן להתחלה עם {REWIND}.", do=show("r-3")),
    P("ובקובץ טקסט חוזרים רק לסימנייה שנשמרה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=wc.code("rc-code", SEEK, size=38),
   panel=st.card("r-1", "rule", f"🔑 {cc('ftell')} · {cc('fseek')} · {cc('rewind')}")
         + st.card("r-2", "rule", f"🔑 {cc('fseek(f, 0, SEEK_END); size = ftell(f);')}")
         + st.card("r-3", "rule", f"🔑 שני מעברים: {cc('rewind(f)')} ביניהם")
         + st.card("r-4", "trap", f"⚠️ טקסט: {cc('fseek')} רק למקום ש-{cc('ftell')} החזירה"))

VIDEO = Video("F06", "files_strings", "מיקום בקובץ: ftell, fseek ו-rewind", [title, cursor, text, exam, recap],
              bank={"21B-A-Q3": None})
