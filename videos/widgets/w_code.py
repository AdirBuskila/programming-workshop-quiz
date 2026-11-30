# -*- coding: utf-8 -*-
"""C code on the stage, shared by every course of this app (all of it is C). Classes are prefixed code-; inline code is a plain <code>.

  code(pfx, src)      a code block in Consolas, LTR, light syntax colouring. Ids: {pfx} the block,
                      {pfx}-h<n> highlight bar of line n (1-based, hidden), {pfx}-l<n> line n (hidden when n is in
                      `hidden`, so a block can be revealed line by line)
  cc(s)               inline code for a subtitle, a card or a panel: <code>…</code> (Consolas, LTR isolate)
  say_code(s, extra)  spell a short C fragment out in Hebrew letters for say= (the voice misreads Latin):
                      say_code("p->next") == "פִּי חֵץ נֶקְסְט". Unknown identifiers raise: pass extra={"name": "…"}
  c_run(src)          compile + run with the local clang (the needhelp checkers' compiler) -> stdout, or None when
                      clang is not on this machine (CI runners): assert on it only when it is not None
"""
import html as _html
import os
import re
import shutil
import subprocess
import tempfile

KEYWORDS = {"typedef", "struct", "union", "int", "char", "float", "double", "void", "long", "short", "unsigned",
            "signed", "const", "static", "extern", "return", "for", "while", "do", "if", "else", "sizeof", "break",
            "continue", "switch", "case", "default", "enum", "NULL", "FILE"}
_TOK = re.compile(r"(/\*.*?\*/|//[^\n]*)|(\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*')|\b([A-Za-z_]\w*)\b|\b(\d+)\b")


def esc(s):
    # '*' as &#42;: a C comment "/* .. */" left as raw text trips hyperframes' visible_markup_comment lint (it renders the same)
    return _html.escape(s, quote=False).replace("*", "&#42;")


def _colour(line):
    out, i = [], 0
    for m in _TOK.finditer(line):
        out.append(esc(line[i:m.start()]))
        com, lit, word, num = m.groups()
        if com:
            out.append(f'<span class="code-c">{esc(com)}</span>')
        elif lit:
            out.append(f'<span class="code-s">{esc(lit)}</span>')
        elif word:
            out.append(f'<span class="code-k">{word}</span>' if word in KEYWORDS else esc(word))
        else:
            out.append(f'<span class="code-n">{num}</span>')
        i = m.end()
    out.append(esc(line[i:]))
    return "".join(out) or " "


def code(pfx, src, hidden=(), size=None, cls=""):
    """src: the C text (leading/trailing blank lines dropped; indentation kept). size: font px (default 30)."""
    lines = src.strip("\n").split("\n")
    rows = []
    for n, ln in enumerate(lines, 1):
        h = " h" if n in hidden else ""
        rows.append(f'<span class="code-ln{h}" id="{pfx}-l{n}"><i id="{pfx}-h{n}" class="code-hi h"></i>'
                    f'<span class="code-t">{_colour(ln)}</span></span>')
    style = f' style="font-size:{size}px"' if size else ""
    return f'<div class="code {cls}" id="{pfx}" dir="ltr"{style}>{"".join(rows)}</div>'


def cc(s):
    """short markup (subtitles are capped at 120 chars including tags); '*' as &#42; so that '**' in code is not
    taken for the subtitle's bold marker"""
    return "<code>" + s.replace("&", "&amp;").replace("<", "&lt;").replace("*", "&#42;") + "</code>"


# ---------------------------------------------------------------- spoken code
SAY = {
    "head": "הֶד", "p": "פִּי", "q": "קְיוּ", "next": "נֶקְסְט", "data": "דֵּיטָה", "NULL": "נָאל", "Item": "אַייטֶם",
    "item": "אַייטֶם", "struct": "סְטְרַקְט", "typedef": "טַייפְּדֶף", "int": "אִינְט", "char": "צָ'אר",
    "void": "ווֹיד", "for": "פוֹר", "while": "ווַייל", "if": "אִיף", "else": "אֶלְס", "return": "רִיטֶרְן",
    "printf": "פְּרִינְט אֶף", "malloc": "מָאלוֹק", "calloc": "קָאלוֹק", "realloc": "רִיאָלוֹק", "free": "פְרִי",
    "sizeof": "סַייז אוֹף", "node": "נוֹד", "number": "נַאמְבֶּר", "prev": "פְּרֶב", "curr": "קֶרְר", "tail": "טֵייל",
    "m": "אֶם", "n": "אֶן", "i": "אַיי", "j": "גֵ'יי", "s": "אֶס", "x": "אִקְס", "N": "אֶן", "M": "אֶם",
    "FILE": "פַייל", "fopen": "אֶף אוֹפֶּן", "fclose": "אֶף קְלוֹז", "fgets": "אֶף גֶטְס", "fgetc": "אֶף גֶט סִי",
    "fscanf": "אֶף סְקַאן אֶף", "fprintf": "אֶף פְּרִינְט אֶף", "strlen": "סְטְר לֶן", "strcpy": "סְטְר קוֹפִּי",
    "strcmp": "סְטְר קוֹמְפֵּר",
}
OPS = [("->", "חֵץ"), ("==", "שווה שווה"), ("!=", "שונה מ"), ("<=", "קטן או שווה ל"), (">=", "גדול או שווה ל"),
       ("++", "פלוס פלוס"), ("&&", "וגם"), ("||", "או"), ("=", "שווה"), ("*", "כוכבית"), ("&", "אמפרסנד"),
       ("+", "ועוד"), ("-", "פחות"), ("<", "קטן מ"), (">", "גדול מ"), ("!", "לא")]


def say_code(s, extra=None):
    words = {**SAY, **(extra or {})}
    out, i = [], 0
    while i < len(s):
        if s[i] in " ;(){}[],\t":
            i += 1
            continue
        m = re.match(r"[A-Za-z_]\w*", s[i:])
        if m:
            w = m.group(0)
            if w not in words:
                raise ValueError(f"say_code: no Hebrew for {w!r} in {s!r} (pass extra={{{w!r}: ...}})")
            out.append(words[w])
            i += m.end()
            continue
        m = re.match(r"\d+", s[i:])
        if m:
            out.append(m.group(0))
            i += m.end()
            continue
        op = next((o for o in OPS if s.startswith(o[0], i)), None)
        if op is None:
            raise ValueError(f"say_code: no Hebrew for {s[i]!r} in {s!r}")
        out.append(op[1])
        i += len(op[0])
    return re.sub(r"(^|\s)([לבמ])\s+", r"\1\2", " ".join(out))


# ---------------------------------------------------------------- running C
CLANG = r"C:\Users\Adir\AppData\Local\Programs\Swift\Toolchains\6.1.0+Asserts\usr\bin\clang"


def c_run(src, stdin=""):
    """stdout of the program (whitespace-normalized), or None when clang is not available here"""
    exe_c = CLANG if os.path.exists(CLANG) else shutil.which("clang")
    if not exe_c:
        return None
    d = tempfile.mkdtemp(prefix="vid_c_")
    try:
        c, exe = os.path.join(d, "t.c"), os.path.join(d, "t.exe")
        with open(c, "w", encoding="utf-8") as f:
            f.write(src)
        r = subprocess.run([exe_c, "-w", "-O0", "-o", exe, c], capture_output=True, text=True, errors="replace")
        if r.returncode:
            raise RuntimeError("c_run: build failed\n" + r.stderr[:1500])
        r = subprocess.run([exe], input=stdin, capture_output=True, text=True, errors="replace", timeout=10)
        return " ".join(r.stdout.split())
    finally:
        shutil.rmtree(d, ignore_errors=True)
