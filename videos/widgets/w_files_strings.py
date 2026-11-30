# -*- coding: utf-8 -*-
"""Files and strings widgets (files_strings course). Every class is prefixed fs-. HTML only, computed here.

  cells(pfx, toks, ...)     a row of character cells: a char array (with '\\0') or the bytes of a file with a cursor.
      toks: one display token per cell ("a", "\\n", "\\0", " ", "?" for garbage). Ids (hidden unless noted):
      {pfx}-t<k>  the token of cell k (hidden only when k in `hidden`)   {pfx}-r<k>  ring on cell k
      {pfx}-p<k>  cursor caret before cell k; k == len(toks) is the end of the file (the EOF slot, when eof=True)
      {pfx}-d<k>  dim veil over cell k (already read)
  textfile(pfx, lines, name)  a text file as an editor shows it: one row per line, ⏎ at each line end.
      {pfx}-l<i> line i (hidden when i in `hidden`), {pfx}-h<i> highlight bar on line i, {pfx}-m<i> a side mark
      (✓ / ✗ / text given in marks={i: html})
  records(pfx, fields, rows)  a binary file of fixed-size records, one record per row. {pfx}-r<i> ring on record i,
      {pfx}-p<i> the cursor arrow before record i (i == len(rows): end of file), {pfx}-ok<i> / {pfx}-no<i> verdicts,
      {pfx}-row<i> the record row (hidden when i in `hidden`)
  console(pfx, rows)        "פלט" box; rows = [[token, …], …]; token k (counted over all rows) is {pfx}-o<k>
  var(pfx, name, values)    name = value; value k is {pfx}-v<k> (show one, hide the previous)
  run(files, body, ...)     write the given files into a temp dir, compile + run the C there (w_code.c_run), and
                            return (stdout, {name: bytes after the run}); (None, None) when clang is not here.
"""
import html as _html
import os
import shutil
import tempfile

import w_code as wc


def esc(s):
    return _html.escape(str(s), quote=True)


SHOW = {"\n": "\\n", "\0": "\\0", " ": "␣", "\r": "\\r"}


def tok(c):
    """display token of a real character"""
    return SHOW.get(c, c)


def cells(pfx, toks, idx=True, hidden=(), eof=False, label=None, size=None, start=0, cls="", eof_label="EOF"):
    """toks: list of display tokens, or a str whose chars are turned into tokens (tok())."""
    if isinstance(toks, str):
        toks = [tok(c) for c in toks]
    st = f' style="--fs-w:{size}px"' if size else ""
    o = [f'<div class="fs-cells {cls}" id="{pfx}"{st}>']
    if label:
        o.append(f'<span class="fs-lab">{esc(label)}</span>')
    for k, t in enumerate(toks):
        special = " fs-esc" if t.startswith("\\") or t in ("␣", "?") else ""
        h = " h" if k in hidden else ""
        ix = f'<span class="fs-ix">{k + start}</span>' if idx else ""
        o.append(f'<div class="fs-cell{special}"><b id="{pfx}-t{k}" class="fs-tk{h}">{esc(t)}</b>'
                 f'<i id="{pfx}-d{k}" class="fs-dim h"></i><i id="{pfx}-r{k}" class="fs-ring h"></i>'
                 f'<i id="{pfx}-p{k}" class="fs-cur h">▲</i>{ix}</div>')
    if eof:
        n = len(toks)
        ix = f'<span class="fs-ix">{n + start}</span>' if idx else ""
        o.append(f'<div class="fs-cell fs-eof"><b class="fs-tk">{esc(eof_label)}</b>'
                 f'<i id="{pfx}-r{n}" class="fs-ring h"></i><i id="{pfx}-p{n}" class="fs-cur h">▲</i>{ix}</div>')
    o.append("</div>")
    return "".join(o)


def textfile(pfx, lines, name="", hidden=(), marks=None, size=None, nl=True, hidden_box=False):
    marks = marks or {}
    st = f' style="font-size:{size}px"' if size else ""
    o = [f'<div class="fs-file{" h" if hidden_box else ""}" id="{pfx}"{st}>']
    if name:
        o.append(f'<div class="fs-fname">📄 {esc(name)}</div>')
    for i, ln in enumerate(lines):
        h = " h" if i in hidden else ""
        m = f'<span id="{pfx}-m{i}" class="fs-mark h">{marks[i]}</span>' if i in marks else ""
        e = '<span class="fs-nl">⏎</span>' if nl else ""
        o.append(f'<div class="fs-line{h}" id="{pfx}-l{i}"><i id="{pfx}-h{i}" class="fs-lhi h"></i>'
                 f'<span class="fs-lt">{esc(ln)}{e}</span>{m}</div>')
    o.append("</div>")
    return "".join(o)


def records(pfx, fields, rows, hidden=(), size=None, offsets=None, name=""):
    """fields: column names; rows: list of tuples (one record each). offsets: byte offset shown per record."""
    st = f' style="font-size:{size}px"' if size else ""
    o = [f'<div class="fs-recs" id="{pfx}"{st}>']
    if name:
        o.append(f'<div class="fs-fname">💾 {esc(name)}</div>')
    head = "".join(f'<span class="fs-f">{esc(f)}</span>' for f in fields)
    o.append(f'<div class="fs-rec fs-head"><span class="fs-off"></span>{head}<span class="fs-v"></span></div>')
    for i, r in enumerate(rows):
        h = " h" if i in hidden else ""
        off = f'{offsets[i]}' if offsets else ""
        cellsh = "".join(f'<span class="fs-f">{esc(v)}</span>' for v in r)
        o.append(f'<div class="fs-rec{h}" id="{pfx}-row{i}"><i id="{pfx}-r{i}" class="fs-rring h"></i>'
                 f'<i id="{pfx}-p{i}" class="fs-rcur h">▶</i><span class="fs-off">{esc(off)}</span>{cellsh}'
                 f'<span class="fs-v"><b id="{pfx}-ok{i}" class="fs-ok h">✓</b><b id="{pfx}-no{i}" class="fs-no h">✗</b></span></div>')
    n = len(rows)
    off = f'{offsets[n]}' if offsets and len(offsets) > n else ""
    o.append(f'<div class="fs-rec fs-end"><i id="{pfx}-p{n}" class="fs-rcur h">▶</i><span class="fs-off">{esc(off)}</span>'
             f'<span class="fs-endt">סוף הקובץ</span></div>')
    o.append("</div>")
    return "".join(o)


def console(pfx, rows, label="פלט", minw=420):
    k, out = 0, []
    for r in rows:
        toks = []
        for t in r:
            toks.append(f'<span id="{pfx}-o{k}" class="h">{esc(t)}</span>')
            k += 1
        out.append(f'<div class="fs-cono">{"".join(toks) or "&nbsp;"}</div>')
    return (f'<div class="fs-con" id="{pfx}" style="min-width:{minw}px"><span class="fs-conl">{label}</span>'
            f'<div class="fs-conrows">{"".join(out)}</div></div>')


def var(pfx, name, values, w=130):
    vs = "".join(f'<b id="{pfx}-v{k}" class="h">{esc(v)}</b>' for k, v in enumerate(values))
    return (f'<div class="fs-var" id="{pfx}"><span class="fs-vn">{esc(name)}</span><span class="fs-eq">=</span>'
            f'<span class="fs-vv" style="min-width:{w}px">{vs}</span></div>')


# ---------------------------------------------------------------- running C on real files
HEAD = "#include <stdio.h>\n#include <stdlib.h>\n#include <string.h>\n#include <ctype.h>\n"


def run(files, body, pre="", out_names=()):
    """files: {name: bytes|str} written (binary, exact bytes) into a fresh temp dir that becomes the cwd of the run;
    body: the statements of main; pre: code above main. Returns (stdout, {name: bytes}) for every name in files and
    out_names, or (None, None) when clang is not on this machine."""
    d = tempfile.mkdtemp(prefix="vid_fs_")
    old = os.getcwd()
    try:
        for n, b in files.items():
            with open(os.path.join(d, n), "wb") as f:
                f.write(b.encode() if isinstance(b, str) else b)
        os.chdir(d)
        r = wc.c_run(f"{HEAD}{pre}\nint main(void)\n{{\n{body}\n    return 0;\n}}\n")
        os.chdir(old)
        if r is None:
            return None, None
        after = {}
        for n in list(files) + list(out_names):
            p = os.path.join(d, n)
            after[n] = open(p, "rb").read() if os.path.exists(p) else None
        return r, after
    finally:
        os.chdir(old)
        shutil.rmtree(d, ignore_errors=True)
