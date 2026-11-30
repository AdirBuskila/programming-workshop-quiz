# Video plan: סדנה מתקדמת בתכנות

One narrated video per guided level (presenter Shosh, 4–6 min): title → idea → 1–2 worked examples animated step by
step → one exam question (or exam part) with its trap → ~20 s recap. Boss levels become walkthroughs of 2–3 exam
questions the boss quiz does not use. Video id = course letter + level number (`videos/app_config.py`):
**L** = linked_lists, **D** = dyn_2d, **F** = files_strings, **T** = c_traps.

Rules for the anchors: a bank id that is NOT in `app_config.quiz_ids()` (the 18 ids the level and boss quizzes use) and
not a content twin of any quiz item of the course. The anchors below are candidates, picked by topic from
`questions.json`; the course agent reads the question and the course's quiz items before using one, and falls back to
"original בסגנון מבחן" when it is a twin or does not fit. Worked examples use new data, never a quiz case.
Code is shown in Consolas (`videos/widgets/w_code.py`), and spelled out in Hebrew in `say=`.

## linked_lists (L) — רשימות מקושרות

| Video | Level | Title | Goal (short) | Boss | Worked examples (planned) | Exam anchor (candidate) |
|---|---|---|---|---|---|---|
| L01 | C01 | איבר, ראש ומעבר ראשון | להגדיר איבר, ראש ו-NULL, ולעבור בלולאה | | print loop on 7→1→9 step by step; maximum of 4→11→6→8 | **22B-A-Q2** (first step: reading the number 9994 from the list; trap: walking with head) — written |
| L02 | C02 | הכנסה לראש ולסוף | ליצור איבר, להכניס לראש/לסוף, ולמה Item** | | insert_head of 6, 2 into an empty list (the list comes out reversed); insert at the tail with a tail pointer | 19S-A-Q2 (build a list of strings from an array in the same order: tail insertion) |
| L03 | C03 | מעבר, ספירה וחיפוש | לספור לפי תנאי, להגיע לאחרון, לחפש, תנאי עצירה בטוח | | count the odd values of a new list; search with `p && p->data != x` (order of the && operands) | 19S-B-Q2 (array of lists: count each list's length before allocating) |
| L04 | C04 | מחיקת איברים | למחוק איבר (כולל הראש) בלי לאבד את ההמשך | | delete one middle node with prev/curr; delete the head and update it through Item** | original בסגנון מבחן (delete all negative values); 23B-B-Q1 (Josephus) as an alternative part |
| L05 | C05 | בניית רשימה חדשה ושמירת סדר | לבנות רשימה חדשה מקלט ולשמור סדר | | copy the multiples of 3 of a list into a new list in order (tail pointer); relink vs new nodes | 24B-B-Q1 (numSeparation: classify an array into lists) |
| L06 | C06 | רשימות מעגליות | לעבור על רשימה מעגלית בלי לולאה אינסופית, ולמצוא מקסימום בממוינת | | do-while sum from an arbitrary node; stop test `p != start` | 21B-A-Q2 (two circular lists: finding the common value with do-while scans) |
| L07 | C07 | היפוך, השוואה ופונקציות עזר | להפוך במקום, להשוות רשימות, לפרק לפונקציית עזר | | reverse 5→6→7 with prev/curr/next, pointer by pointer; equality of two lists with a parallel walk | 24B-A-Q1 (numListCmp: compare two digit lists directly) |
| L08 | C08 | מבחן גמר: שאלות מהמבחן | שאלות רשימות בגודל מבחן | ✓ | walkthrough of 2–3 exam questions | 23B-B-Q1 (Josephus), 19B-B-Q2 (sorted insert of strings), 23B-A-Q1 (polynomial list) |

## dyn_2d (D) — מערכים דינמיים ודו-ממדיים

| Video | Level | Title | Goal (short) | Boss | Worked examples (planned) | Exam anchor (candidate) |
|---|---|---|---|---|---|---|
| D01 | C01 | מערך של מצביעים: int ** | מה מטריצה דינמית בזיכרון, הטיפוסים של m, m[i], m[i][j] | | memory picture of a 3×4 int** (pointer array + rows); types of m, m[1], m[1][2] | 22B-A-Q4b (what does q point to) |
| D02 | C02 | הקצאת מטריצה rows × cols | פונקציה שמקצה מטריצה מאופסת וכמה בתים | | alloc 2×5 with calloc per row; byte count with sizeof(int*) and sizeof(int) | original בסגנון מבחן (allocate an n×n 0/1 matrix); 22B-B-Q2 allocation part as an alternative |
| D03 | C03 | שחרור: שורות ואז המערך החיצוני | לשחרר נכון, לספור free, לזהות דליפות | | free order for a 4-row matrix (rows, then the outer array); the leak when the order is reversed | 24B-A-Q5a (what happens after free) |
| D04 | C04 | מטריצה סטטית לדינמית | להעתיק A[][N] לדינמית ולהבחין בין int A[][N] ל-int ** | | copy a 2×3 static matrix; why int A[][3] is not int ** | 19B-A-Q3 (static matrix with COLS to a new dynamic array) |
| D05 | C05 | מערך משונן: משולשים | להקצות משולש עם שורות באורכים שונים, אורכים ואינדקסים | | lower triangle of order 4 (row i has i+1 cells); index mapping from a full matrix | 19B-B-Q3 (rows = runs of even/odd numbers, jagged lengths) |
| D06 | C06 | החזרה by reference: ***out ו-*size | להחזיר מערך/מטריצה וגודל דרך פרמטרים | | return a filtered array through int **out and int *size; the parentheses in (*out)[k] | 20B-A-Q1 (swap rows of a jagged array with its SIZE array) |
| D07 | C07 | מערך של מבנים ו-realloc | struct {size, ptr}, מילוי ו-realloc | | array of 3 structs, fill a row, shrink it with realloc to its real size | 24B-B-Q5b or 22B-A-Q4c (realloc MCQ; not realloc(p, 0), which the lesson covers) |
| D08 | C08 | אלוף: שאלות אמיתיות ממבחנים | שאלות מבחן על מטריצות, משולשים ומערכי מבנים | ✓ | walkthrough of 2–3 exam questions | 19S-A-Q3 (two jagged arrays with size arrays), 22B-B-Q2 (friendship matrix) |

## files_strings (F) — קבצים ומחרוזות

| Video | Level | Title | Goal (short) | Boss | Worked examples (planned) | Exam anchor (candidate) |
|---|---|---|---|---|---|---|
| F01 | C01 | פתיחה, מצבים וכתיבה | לפתוח במצב הנכון, לבדוק NULL, לכתוב ולסגור | | "w" vs "a" on a file that holds `XY`; fputs vs puts and the newline | 20B-B-Q4d (opening a binary file) or 22B-B-Q4c (the false statement about files) |
| F02 | C02 | קריאת מספרים ומילים עם fscanf | לקרוא מספרים ומילים בלולאה שנעצרת בסוף | | `while (fscanf(f, "%d", &x) == 1)` sum on a new file; words with %s | 22B-A-Q4a (the `1 2 3 4 5 ` file and a read loop) |
| F03 | C03 | תו אחר תו ושורה אחר שורה | fgetc ו-fgets והסרת '\n' | | count lines with fgetc (int c, EOF); fgets + strcspn to drop the newline | 19B-B-Q1 (copy lines and append a check digit) |
| F04 | C04 | feof ולולאות קריאה נכונות | מתי feof אמת, לולאה שלא רצה פעם נוספת | | the extra iteration of `while (!feof(f))` on a 3-number file; the fixed loop | 23B-A-Q5a (the true statement about files) |
| F05 | C05 | קבצים בינאריים: רשומות עם fwrite ו-fread | לכתוב רשומות, לקרוא בלולאה ולסנן | | write 3 records of a new struct, read them back with `fread(...) == 1` and filter | 22B-A-Q3 (appropriateAppartment, binary file of structs) |
| F06 | C06 | מיקום בקובץ: ftell, fseek ו-rewind | איפה הסמן, לקפוץ, לחזור, גודל קובץ | | ftell after reading 5 chars; file size with fseek(f, 0, SEEK_END); record k with fseek | 21B-B-Q4d (two lines with binary file pointers) |
| F07 | C07 | תבניות מהמבחן: מילה שלמה, סינון שורות, טקסט לבינארי | שלוש תבניות הפונקציות החוזרות | | whole-word count in a new sentence; filter lines to a new file | 19S-B-Q1 (split decoded lines into two output files) |
| F08 | C08 | מבחן גמר: שאלות מהמבחן | שאלות קבצים בגודל מבחן | ✓ | walkthrough of 2–3 exam questions | 22B-B-Q3 (appropriateCar, binary), 23B-B-Q2 (films, binary), 21B-B-Q1 (merge sorted lines) |

## c_traps (T) — מלכודות C

| Video | Level | Title | Goal (short) | Boss | Worked examples (planned) | Exam anchor (candidate) |
|---|---|---|---|---|---|---|
| T01 | C01 | תווים הם מספרים | printf עם תו, '0' מול 0 | | `printf("%d %c", 'C', 'C' + 2)`; `'9' - '0'` on a new digit | 20B-A-Q5 (bonus output question; check it is a char trap) |
| T02 | C02 | חילוק שלם ושארית | חילוק ושארית של שלמים (גם שליליים), שלם מול ממשי | | -7 / 2 and -7 % 2; 7 / 2 * 2.0 vs 7 / 2.0 * 2 | 20B-B-Q5 (bonus output question) |
| T03 | C03 | קדימויות והשמה | = מול ==, סיביות מול לוגיות, סדר חישוב | | `if (x = 0)`; `a & b` vs `a && b` on new values | 23B-B-Q5a (which expression does not print 0) |
| T04 | C04 | sizeof | sizeof של מערכים ומחרוזות, מול strlen | | sizeof vs strlen of `"code"`; sizeof of an array parameter | 22B-B-Q4b (output of a static-array program) |
| T05 | C05 | מחרוזות ומצביעים | מערך תווים מול מצביע לקבוע, השוואה, כתיבה אסורה | | `char s[] = "hi"` vs `char *t = "hi"`; == vs strcmp | 20B-B-Q4c (`"abcd" - "xyz"`) |
| T06 | C06 | קריאה מקבצים | מה מדפיסה לולאת קריאה, EOF, feof, fgets | | char c vs int c with EOF; fgets keeps the newline | 21B-A-Q5 or 19B-B-Q5 (bonus output; check the topic fits) |
| T07 | C07 | אתחול והקצאה | ערך התחלתי לכל סוג משתנה, malloc/calloc/realloc | | global vs local vs static int; malloc vs calloc contents | 21B-A-Q4a (what is initialized by default) |
| T08 | C08 | מבנים, איחוד וטווח | העתקת מבנה, כתיבה לאיחוד, הסתרת גלובלי, קדם-מעבד | | struct copy is a value copy; union fields share memory; a local hiding a global | 19S-B-Q4a (struct vs union) or 23B-A-Q4 (scope output) |
| T09 | C09 | אתגר המלכודות | שאלות מלכודת אמיתיות מהמבחנים | ✓ | walkthrough of 2–3 exam questions | 22B-B-Q5, 23B-A-Q6, 19S-A-Q5 (bonus output questions) |
