# -*- coding: utf-8 -*-
"""Dynamic 2-D array widgets (dyn_2d course): the pointer array with its separately allocated rows (int **), jagged
rows, an array of structs {size, ptr}, a contiguous static matrix, a 1-D array, and the by-reference picture
(caller variables and the function's pointers to them). Everything is SVG computed here; classes are prefixed d2-.

  matrix(pfx, rows, ...)   var box (name) -> pointer array (contiguous, top to bottom) -> one row block per pointer.
      rows: list of lists of cell texts (None = empty cell, "?" = garbage); a row None = NULL pointer.
      structs=True: each pointer cell is a struct [size | ptr] (sizes from len(row)).
      Ids (all hidden at start unless said otherwise):
        {pfx}-hv           ring on the variable box
        {pfx}-outer        the pointer array + the var arrow (visible; hidden when build=True)
        {pfx}-hp<i>        ring on pointer cell i (or on the ptr field of struct i)
        {pfx}-hs<i>        ring on the size field of struct i (structs=True)
        {pfx}-row<i>       row i: its block, values and arrow (visible; hidden when build=True)
        {pfx}-a<i>         the arrow of row i (inside row<i>, visible: hide it to cut the link)
        {pfx}-hr<i>        ring around row i            {pfx}-hc<i>_<j>  ring on cell (i, j)
        {pfx}-v<i>_<j>     value of cell (i, j) (visible; hidden when vals_hidden=True)
        {pfx}-w<i>_<j>     second value of cell (i, j) from alt={(i, j): text} (hide v, show w)
        {pfx}-x<i>         row i freed (crossed out)    {pfx}-xo  pointer array freed (crossed out)
        {pfx}-lk<i>        red ring: row i leaked       {pfx}-ad  address layer (addrs=)
  block(pfx, rows, name)   a static matrix: one contiguous strip, row after row. Ids {pfx}-hr<i>, {pfx}-hc<i>_<j>
  arr(pfx, values, name)   a 1-D array with indexes. Ids {pfx}-hc<j>, {pfx}-v<j>, {pfx}-w<j> (alt=), {pfx}-x (freed)
  byref(pfx, caller, callee, links, array)   caller and callee frames; see the docstring there.
"""
import html as _html

ADDRS = ["0x7A0", "0x3C8", "0x910", "0x5E0", "0x2B8", "0x860", "0x448"]   # scattered: separate allocations


def esc(s):
    return _html.escape(str(s), quote=True)


def _svg(pfx, W, H, maxw, hidden=False, cls=""):
    w = min(maxw, W)
    return (f'<svg class="d2-svg{" h" if hidden else ""} {cls}" id="{pfx}" viewBox="0 0 {W} {H}" width="{w:.0f}" '
            f'height="{H * w / W:.0f}" direction="ltr"><defs>'
            f'<marker id="{pfx}-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            '<path d="M0,0 L10,5 L0,10 z" fill="#c9cdf0"/></marker></defs>')


def _cell(x, y, w, h, txt, vid=None, hidden=False, cls="d2-val"):
    t = "" if txt is None else str(txt)
    c = "d2-garb" if t == "?" else cls
    i = f' id="{vid}"' if vid else ""
    return f'<text{i} x="{x + w / 2}" y="{y + h / 2 + 12}" class="{c}{" h" if hidden else ""}">{esc(t)}</text>'


# pointer array geometry
TOP, PITCH, PW, SW, CW, RH = 118, 92, 104, 78, 74, 64
HC = ' class="h"'


def matrix(pfx, rows, name="m", vtype=None, structs=False, build=False, vals_hidden=False, alt=None, addrs=None,
           offsets=None, maxw=1000, hidden=False, idx=True, gap=120):
    alt = alt or {}
    n = len(rows)
    px = 96                                   # pointer column left edge
    cw0 = (SW if structs else 0) + PW         # width of one pointer / struct cell
    rx0 = px + cw0 + gap
    offs = offsets or [(0, 34, 10, 46, 18, 40, 4)[i % 7] for i in range(n)]
    maxlen = max([len(r) for r in rows if r] or [1])
    W = rx0 + max(offs[:n] or [0]) + maxlen * CW + 30
    H = TOP + n * PITCH + 24
    o = [_svg(pfx, W, H, maxw, hidden)]
    vx = px + (SW if structs else 0)          # var box sits above the ptr column
    o.append(f'<text x="{vx - 16}" y="{62}" class="d2-name" text-anchor="end">{esc(name)}</text>'
             f'<rect x="{vx}" y="22" width="{PW}" height="58" rx="10" class="d2-var"/>'
             f'<rect id="{pfx}-hv" x="{vx - 6}" y="16" width="{PW + 12}" height="70" rx="13" class="d2-ring h"/>')
    if vtype:
        o.append(f'<text x="{vx + PW + 16}" y="{60}" class="d2-type">{esc(vtype)}</text>')
    outer = [f'<circle cx="{vx + PW / 2}" cy="51" r="7" class="d2-dot"/>'
             f'<path d="M{vx + PW / 2},{59} L{vx + PW / 2},{TOP - 5}" class="d2-arrow" marker-end="url(#{pfx}-ah)"/>']
    for i in range(n):
        y = TOP + i * PITCH
        if structs:
            outer.append(f'<rect x="{px}" y="{y}" width="{SW}" height="{PITCH}" class="d2-ptr"/>'
                         f'<rect x="{px + SW}" y="{y}" width="{PW}" height="{PITCH}" class="d2-ptr"/>')
        else:
            outer.append(f'<rect x="{px}" y="{y}" width="{PW}" height="{PITCH}" class="d2-ptr"/>')
        if idx:
            outer.append(f'<text x="{px - 14}" y="{y + PITCH / 2 + 10}" class="d2-idx" text-anchor="end">[{i}]</text>')
    outer.append(f'<rect x="{px}" y="{TOP}" width="{cw0}" height="{n * PITCH}" rx="6" class="d2-outline"/>')
    if structs:
        outer.append(f'<text x="{px + SW / 2}" y="{TOP - 10}" class="d2-fld">size</text>'
                     f'<text x="{px + SW + PW / 2}" y="{TOP - 10}" class="d2-fld">ptr</text>')
    o.append(f'<g id="{pfx}-outer"{HC if build else ""}>{"".join(outer)}</g>')
    ad = []
    for i, r in enumerate(rows):
        y = TOP + i * PITCH
        cy = y + PITCH / 2
        dx = px + (SW if structs else 0) + PW / 2 + 14
        g = []
        if structs:
            g.append(_cell(px, y, SW, PITCH, 0 if r is None else len(r)))
        if r is None:
            g.append(f'<text x="{px + (SW if structs else 0) + PW / 2}" y="{cy + 9}" class="d2-null">NULL</text>')
        else:
            rx = rx0 + offs[i]
            ry = cy - RH / 2
            g.append(f'<g id="{pfx}-a{i}"><circle cx="{dx}" cy="{cy}" r="7" class="d2-dot"/>'
                     f'<path d="M{dx + 8},{cy} C{dx + 60},{cy} {rx - 50},{cy} {rx - 5},{cy}" class="d2-arrow" '
                     f'marker-end="url(#{pfx}-ah)"/></g>')
            for j, v in enumerate(r):
                x = rx + j * CW
                g.append(f'<rect x="{x}" y="{ry}" width="{CW}" height="{RH}" class="d2-cellbox"/>')
                g.append(_cell(x, ry, CW, RH, v, f"{pfx}-v{i}_{j}", vals_hidden))
                if (i, j) in alt:
                    g.append(_cell(x, ry, CW, RH, alt[(i, j)], f"{pfx}-w{i}_{j}", True, "d2-val d2-new"))
            if r:
                g.append(f'<rect x="{rx}" y="{ry}" width="{len(r) * CW}" height="{RH}" rx="6" class="d2-outline"/>')
            if addrs:
                ad.append(f'<text x="{rx}" y="{ry - 6}" class="d2-ad">{esc(addrs[i])}</text>')
        o.append(f'<g id="{pfx}-row{i}"{HC if build else ""}>{"".join(g)}</g>')
    if ad:
        o.append(f'<g id="{pfx}-ad" class="h">{"".join(ad)}</g>')
    # rings + overlays last (on top)
    for i, r in enumerate(rows):
        y = TOP + i * PITCH
        cy = y + PITCH / 2
        pxx = px + (SW if structs else 0)
        o.append(f'<rect id="{pfx}-hp{i}" x="{pxx + 4}" y="{y + 4}" width="{PW - 8}" height="{PITCH - 8}" rx="8" class="d2-ring2 h"/>')
        if structs:
            o.append(f'<rect id="{pfx}-hs{i}" x="{px + 4}" y="{y + 4}" width="{SW - 8}" height="{PITCH - 8}" rx="8" class="d2-ring2 h"/>')
        if r:
            rx = rx0 + offs[i]
            ry = cy - RH / 2
            L = len(r) * CW
            o.append(f'<rect id="{pfx}-hr{i}" x="{rx - 7}" y="{ry - 7}" width="{L + 14}" height="{RH + 14}" rx="12" class="d2-ring h"/>'
                     f'<rect id="{pfx}-lk{i}" x="{rx - 7}" y="{ry - 7}" width="{L + 14}" height="{RH + 14}" rx="12" class="d2-ringbad h"/>'
                     f'<g id="{pfx}-x{i}" class="h"><rect x="{rx}" y="{ry}" width="{L}" height="{RH}" rx="6" class="d2-freed"/>'
                     f'<path d="M{rx + 6},{ry + 6} L{rx + L - 6},{ry + RH - 6} M{rx + 6},{ry + RH - 6} L{rx + L - 6},{ry + 6}" class="d2-cross"/></g>')
            for j in range(len(r)):
                x = rx + j * CW
                o.append(f'<rect id="{pfx}-hc{i}_{j}" x="{x + 3}" y="{ry + 3}" width="{CW - 6}" height="{RH - 6}" rx="8" class="d2-ring2 h"/>')
    L = n * PITCH
    o.append(f'<g id="{pfx}-xo" class="h"><rect x="{px}" y="{TOP}" width="{cw0}" height="{L}" rx="6" class="d2-freed"/>'
             f'<path d="M{px + 6},{TOP + 6} L{px + cw0 - 6},{TOP + L - 6} M{px + 6},{TOP + L - 6} L{px + cw0 - 6},{TOP + 6}" class="d2-cross"/></g>')
    o.append("</svg>")
    return "".join(o)


def block(pfx, rows, name="A", maxw=1000, hidden=False, cw=70):
    """a static matrix: all cells in one contiguous strip; a thick bar between rows; row labels name[i] above"""
    nr, nc = len(rows), len(rows[0])
    x0, y0, h = 20, 64, 66
    W = x0 * 2 + nr * nc * cw
    H = y0 + h + 54
    o = [_svg(pfx, W, H, maxw, hidden)]
    for i, r in enumerate(rows):
        xs = x0 + i * nc * cw
        o.append(f'<text x="{xs + nc * cw / 2}" y="{y0 - 18}" class="d2-fld2">{esc(name)}[{i}]</text>')
        for j, v in enumerate(r):
            x = xs + j * cw
            o.append(f'<rect x="{x}" y="{y0}" width="{cw}" height="{h}" class="d2-cellbox"/>')
            o.append(_cell(x, y0, cw, h, v))
            o.append(f'<text x="{x + cw / 2}" y="{y0 + h + 34}" class="d2-ix">{j}</text>')
    o.append(f'<rect x="{x0}" y="{y0}" width="{nr * nc * cw}" height="{h}" rx="6" class="d2-outline"/>')
    for i in range(1, nr):
        x = x0 + i * nc * cw
        o.append(f'<line x1="{x}" y1="{y0 - 8}" x2="{x}" y2="{y0 + h + 8}" class="d2-rowbar"/>')
    for i in range(nr):
        xs = x0 + i * nc * cw
        o.append(f'<rect id="{pfx}-hr{i}" x="{xs + 3}" y="{y0 - 5}" width="{nc * cw - 6}" height="{h + 10}" rx="10" class="d2-ring h"/>')
        for j in range(nc):
            o.append(f'<rect id="{pfx}-hc{i}_{j}" x="{xs + j * cw + 3}" y="{y0 + 3}" width="{cw - 6}" height="{h - 6}" rx="8" class="d2-ring2 h"/>')
    o.append("</svg>")
    return "".join(o)


def arr(pfx, values, name=None, alt=None, maxw=1000, hidden=False, cw=74, vals_hidden=False, idx=True):
    alt = alt or {}
    nw = 30 + 22 * len(name) if name else 0
    x0, y0, h = 14 + nw, 14, 64
    W = x0 + len(values) * cw + 20
    H = y0 + h + (44 if idx else 14)
    o = [_svg(pfx, W, H, maxw, hidden)]
    if name:
        o.append(f'<text x="{x0 - 16}" y="{y0 + h / 2 + 11}" class="d2-name" text-anchor="end">{esc(name)}</text>')
    for j, v in enumerate(values):
        x = x0 + j * cw
        o.append(f'<rect x="{x}" y="{y0}" width="{cw}" height="{h}" class="d2-cellbox"/>')
        o.append(_cell(x, y0, cw, h, v, f"{pfx}-v{j}", vals_hidden))
        if j in alt:
            o.append(_cell(x, y0, cw, h, alt[j], f"{pfx}-w{j}", True, "d2-val d2-new"))
        if idx:
            o.append(f'<text x="{x + cw / 2}" y="{y0 + h + 32}" class="d2-ix">{j}</text>')
    L = len(values) * cw
    o.append(f'<rect x="{x0}" y="{y0}" width="{L}" height="{h}" rx="6" class="d2-outline"/>')
    for j in range(len(values)):
        o.append(f'<rect id="{pfx}-hc{j}" x="{x0 + j * cw + 3}" y="{y0 + 3}" width="{cw - 6}" height="{h - 6}" rx="8" class="d2-ring2 h"/>')
    o.append(f'<g id="{pfx}-x" class="h"><rect x="{x0}" y="{y0}" width="{L}" height="{h}" rx="6" class="d2-freed"/>'
             f'<path d="M{x0 + 6},{y0 + 6} L{x0 + L - 6},{y0 + h - 6} M{x0 + 6},{y0 + h - 6} L{x0 + L - 6},{y0 + 6}" class="d2-cross"/></g>')
    o.append("</svg>")
    return "".join(o)


def byref(pfx, caller, callee, fname, array=None, arr_from=None, maxw=1000, hidden=False):
    """two frames side by side: the caller's variables (left) and the function's parameters (right).
    caller: [(name, [value texts])]; value k has id {pfx}-<name>-v<k> (the first is visible; show/hide to change it).
            A value "->" draws a dot with an arrow to the array: id {pfx}-<name>-arr (hidden).
    callee: [(name, target caller name)]: a pointer parameter with an arrow into that caller box: id {pfx}-<name>-p.
    array:  cell texts of a new array drawn under the frames (id {pfx}-arr, hidden); cells ring {pfx}-hc<k>,
            values {pfx}-av<k> (hidden; shown when filled).
    Rings: {pfx}-h-<name> on any box."""
    W, BW, BH = 1000, 150, 70
    rows = max(len(caller), len(callee))
    fy, rowh = 30, 104
    FH = 70 + rows * rowh
    H = fy + FH + (190 if array else 20)
    o = [_svg(pfx, W, H, maxw, hidden)]
    L, R = (20, 430), (570, 980)
    for (x0, x1), title in ((L, "main"), (R, fname)):
        o.append(f'<rect x="{x0}" y="{fy}" width="{x1 - x0}" height="{FH}" rx="16" class="d2-frame"/>'
                 f'<text x="{x0 + 22}" y="{fy + 40}" class="d2-ftitle">{esc(title)}</text>')
    pos = {}
    for k, (name, vals) in enumerate(caller):
        x, y = L[1] - BW - 34, fy + 64 + k * rowh
        pos[name] = (x, y)
        o.append(f'<text x="{x - 16}" y="{y + BH / 2 + 11}" class="d2-name" text-anchor="end">{esc(name)}</text>'
                 f'<rect x="{x}" y="{y}" width="{BW}" height="{BH}" rx="10" class="d2-var"/>')
        for v_i, v in enumerate(vals):
            hid = " h" if v_i else ""
            if v == "->":
                o.append(f'<g id="{pfx}-{name}-v{v_i}" class="{hid.strip()}"><circle cx="{x + BW / 2}" cy="{y + BH / 2}" r="7" class="d2-dot"/></g>')
            else:
                o.append(f'<text id="{pfx}-{name}-v{v_i}" x="{x + BW / 2}" y="{y + BH / 2 + 12}" '
                         f'class="{"d2-garb" if v == "?" else "d2-val"}{hid}">{esc(v)}</text>')
    for k, (name, tgt) in enumerate(callee):
        x, y = R[0] + 150, fy + 64 + k * rowh
        o.append(f'<text x="{x + BW + 16}" y="{y + BH / 2 + 11}" class="d2-name">{esc(name)}</text>'
                 f'<rect x="{x}" y="{y}" width="{BW}" height="{BH}" rx="10" class="d2-var"/>')
        tx, ty = pos[tgt]
        o.append(f'<g id="{pfx}-{name}-p" class="h"><circle cx="{x + BW / 2}" cy="{y + BH / 2}" r="7" class="d2-dot"/>'
                 f'<path d="M{x + BW / 2 - 9},{y + BH / 2} C{x - 40},{y + BH / 2} {tx + BW + 80},{ty + BH / 2} {tx + BW + 5},{ty + BH / 2}" '
                 f'class="d2-arrow2" marker-end="url(#{pfx}-ah)"/></g>')
        pos[name] = (x, y)
    if array:
        ax, ay, cw, h = 250, fy + FH + 60, 74, 64
        cells = []
        for j, v in enumerate(array):
            x = ax + j * cw
            cells.append(f'<rect x="{x}" y="{ay}" width="{cw}" height="{h}" class="d2-cellbox"/>'
                         + _cell(x, ay, cw, h, v, f"{pfx}-av{j}", True)
                         + f'<text x="{x + cw / 2}" y="{ay + h + 32}" class="d2-ix">{j}</text>')
        cells.append(f'<rect x="{ax}" y="{ay}" width="{len(array) * cw}" height="{h}" rx="6" class="d2-outline"/>')
        sx, sy = pos[arr_from]
        ex = ax + len(array) * cw                  # leave the box to the right and enter the array from its right end
        cells.append(f'<path d="M{sx + BW / 2 + 8},{sy + BH / 2} C{ex + 90},{sy + BH / 2} {ex + 90},{ay + h / 2} {ex + 5},{ay + h / 2}" '
                     f'class="d2-arrow" marker-end="url(#{pfx}-ah)"/>')
        o.append(f'<g id="{pfx}-arr" class="h">{"".join(cells)}</g>')
        for j in range(len(array)):
            o.append(f'<rect id="{pfx}-hc{j}" x="{ax + j * cw + 3}" y="{ay + 3}" width="{cw - 6}" height="{h - 6}" rx="8" class="d2-ring2 h"/>')
    for name, (x, y) in pos.items():
        o.append(f'<rect id="{pfx}-h-{name}" x="{x - 6}" y="{y - 6}" width="{BW + 12}" height="{BH + 12}" rx="13" class="d2-ring h"/>')
    o.append("</svg>")
    return "".join(o)


def grid(pfx, rows, labels=None, cw=64, h=56, heads=True, maxw=1000, hidden=False):
    """a plain table of numbers (an exam's example matrix). Row index on the left, column index on top (heads).
    labels: text right of each row, hidden: {pfx}-lb<i>. Ids {pfx}-hr<i> ring around row i, {pfx}-hc<i>_<j> cell,
    {pfx}-dim<i> row dimmed (dropped), {pfx}-hk<j> ring around column j."""
    nr = len(rows)
    nc = max(len(r) for r in rows)
    x0, y0 = 62, (44 if heads else 10)
    lw = 30 + 16 * max((len(s) for s in labels), default=0) if labels else 0
    W = x0 + nc * cw + lw + 20
    H = y0 + nr * h + 14
    o = [_svg(pfx, W, H, maxw, hidden)]
    if heads:
        for j in range(nc):
            o.append(f'<text x="{x0 + j * cw + cw / 2}" y="{y0 - 12}" class="d2-ix">{j}</text>')
    for i, r in enumerate(rows):
        y = y0 + i * h
        o.append(f'<text x="{x0 - 16}" y="{y + h / 2 + 9}" class="d2-idx" text-anchor="end">{i}</text>')
        for j, v in enumerate(r):
            x = x0 + j * cw
            o.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{h}" class="d2-cellbox"/>'
                     f'<text x="{x + cw / 2}" y="{y + h / 2 + 10}" class="d2-gval">{esc(v)}</text>')
        if labels:
            o.append(f'<text id="{pfx}-lb{i}" x="{x0 + nc * cw + 22}" y="{y + h / 2 + 9}" class="d2-lbl h">{esc(labels[i])}</text>')
    for i, r in enumerate(rows):
        y = y0 + i * h
        o.append(f'<rect id="{pfx}-dim{i}" x="{x0}" y="{y}" width="{len(r) * cw}" height="{h}" class="d2-freed h"/>')
        o.append(f'<rect id="{pfx}-hr{i}" x="{x0 - 4}" y="{y - 3}" width="{len(r) * cw + 8}" height="{h + 6}" rx="9" class="d2-ring h"/>')
        for j in range(len(r)):
            o.append(f'<rect id="{pfx}-hc{i}_{j}" x="{x0 + j * cw + 3}" y="{y + 3}" width="{cw - 6}" height="{h - 6}" rx="7" class="d2-ring2 h"/>')
    for j in range(nc):
        o.append(f'<rect id="{pfx}-hk{j}" x="{x0 + j * cw - 3}" y="{y0 - 4}" width="{cw + 6}" height="{nr * h + 8}" rx="9" class="d2-ring h"/>')
    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------- C harness
PRE = "#include <stdio.h>\n#include <stdlib.h>\n#include <string.h>\n"


def c_main(defs, body):
    """C source: includes, top-level definitions, then main with body"""
    return f"{PRE}{defs}\nint main(void)\n{{\n{body}\n    return 0;\n}}\n"
