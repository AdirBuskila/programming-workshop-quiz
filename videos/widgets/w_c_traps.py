# -*- coding: utf-8 -*-
"""Widgets of the c_traps course (מלכודות C): memory cells, a console, a variable, step-by-step calculations and a
small two-column table. Plain HTML (LTR where it holds code); every class is prefixed ct-.

  cells(pfx, vals, ...)   a row of boxes (a char array, a string literal, bytes). vals[i] is a string, or a list of
                          strings = the values the cell takes over time. Ids: {pfx}-v<i>-<k> value k of cell i (value 0
                          shown, the others hidden), {pfx}-r<i> ring on cell i, {pfx}-k<i> the code under cell i
                          (hidden), {pfx}-x<i> the cell greyed out (hidden). idx=True writes the index under each cell;
                          small=True: narrower boxes (up to 12 cells fit the split stage).
  console(pfx, tokens)    "פלט" box; token k is {pfx}-o<k> (hidden)
  var(pfx, name, values)  name = value; value k is {pfx}-v<k> (all hidden: show one, hide the previous)
  steps(pfx, lines)       LTR lines (code-like text) revealed one by one: {pfx}-s<k>; {pfx}-m<k> = a mark on line k
  table(pfx, head, rows)  a two-or-more column table; row k is {pfx}-r<k> (hidden when hidden=True)
"""
import html as _html


def esc(s):
    return _html.escape(str(s), quote=True).replace("*", "&#42;")


def cells(pfx, vals, codes=None, idx=True, hidden=False, size=None, start=0, small=False):
    out = []
    for i, v in enumerate(vals):
        alts = v if isinstance(v, (list, tuple)) else [v]
        vv = "".join(f'<b id="{pfx}-v{i}-{k}" class="ct-val{" h" if k else ""}">{esc(a)}</b>' for k, a in enumerate(alts))
        code = f'<span id="{pfx}-k{i}" class="ct-code h">{esc(codes[i])}</span>' if codes else ""
        ix = f'<span class="ct-idx">{i + start}</span>' if idx else ""
        out.append(f'<div class="ct-cell"><i id="{pfx}-x{i}" class="ct-grey h"></i><i id="{pfx}-r{i}" class="ct-ring h"></i>'
                   f'<span class="ct-box">{vv}</span>{code}{ix}</div>')
    st = f' style="font-size:{size}px"' if size else ""
    return f'<div class="ct-cells{" sm" if small else ""}{" h" if hidden else ""}" id="{pfx}" dir="ltr"{st}>{"".join(out)}</div>'


def console(pfx, tokens, label="פלט", hidden=False):
    toks = "".join(f'<span id="{pfx}-o{k}" class="h">{esc(t)}</span>' for k, t in enumerate(tokens))
    return (f'<div class="ct-con{" h" if hidden else ""}" id="{pfx}"><span class="ct-conl">{label}</span>'
            f'<span class="ct-cono">{toks}</span></div>')


def var(pfx, name, values, hidden=False):
    vs = "".join(f'<b id="{pfx}-v{k}" class="h">{esc(v)}</b>' for k, v in enumerate(values))
    return (f'<div class="ct-var{" h" if hidden else ""}" id="{pfx}"><span class="ct-vn">{esc(name)}</span>'
            f'<span class="ct-eq">=</span><span class="ct-vv">{vs}</span></div>')


def steps(pfx, lines, size=None, hidden_all=True):
    rows = []
    for k, ln in enumerate(lines):
        h = " h" if hidden_all else ""
        rows.append(f'<div id="{pfx}-s{k}" class="ct-step{h}"><i id="{pfx}-m{k}" class="ct-mark h"></i>'
                    f'<span>{esc(ln)}</span></div>')
    st = f' style="font-size:{size}px"' if size else ""
    return f'<div class="ct-steps" id="{pfx}" dir="ltr"{st}>{"".join(rows)}</div>'


def table(pfx, head, rows, hidden=True, size=None, ltr_cols=(0,)):
    """head: column titles (HTML); rows: lists of HTML cells. Columns in ltr_cols are code (LTR, Consolas)."""
    th = "".join(f"<th>{h}</th>" for h in head)
    body = []
    for k, r in enumerate(rows):
        tds = "".join(f'<td class="{"ct-ltr" if j in ltr_cols else ""}">{c}</td>' for j, c in enumerate(r))
        body.append(f'<tr id="{pfx}-r{k}" class="{"h" if hidden else ""}">{tds}</tr>')
    st = f' style="font-size:{size}px"' if size else ""
    return (f'<table class="ct-tab" id="{pfx}" dir="rtl"{st}><thead><tr>{th}</tr></thead>'
            f'<tbody>{"".join(body)}</tbody></table>')
