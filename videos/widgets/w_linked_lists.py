# -*- coding: utf-8 -*-
"""Linked-list widgets (linked_lists course): a chain of nodes [data | next] with head, NULL, pointer markers,
addresses, a console line and a variable that changes value; plus the C harness that checks a traversal.
Everything is SVG/HTML computed here; classes are prefixed ll-.

  chain(pfx, values, ...)   the list. Ids (hidden at start):
      {pfx}-p<i>   pointer marker (name over an arrow) above node i; i == len(values) is the NULL spot
      {pfx}-hn<i>  ring around node i        {pfx}-hd<i> / {pfx}-hx<i>  ring on its data / next cell
      {pfx}-ad     the address layer (address under each node, and inside each next cell)
      {pfx}-hh     ring on the head cell     {pfx}-null  ring on the NULL label
  console(pfx, tokens)      "פלט" box; token k is {pfx}-o<k>
  var(pfx, name, values)    name = value; value k is {pfx}-v<k> (show one, hide the previous)
  c_list(values, body, field="data")   a C program that builds the list with malloc in this order and runs body
                            (use with w_code.c_run to check what a traversal prints)
"""
import html as _html

ADDRS = ["0x5A0", "0x8C0", "0x3F0", "0x710", "0x2B0", "0x9E0", "0x460"]   # scattered on purpose: no contiguous block


def esc(s):
    return _html.escape(str(s), quote=True)


NW_D, NW_N, NH, GAP, HEAD_W = 96, 76, 84, 92, 84
Y0 = 116            # top of the node boxes


def _x(i):
    """left edge of node i"""
    return 30 + HEAD_W + GAP + i * (NW_D + NW_N + GAP)


def chain(pfx, values, marker="p", addrs=None, head="head", maxw=1000, hidden=False, null_label="NULL"):
    n = len(values)
    addrs = list(addrs or ADDRS[:n])
    xnull = _x(n) if n else 30 + HEAD_W + GAP
    W = xnull + 110
    H = 270
    o = [f'<svg class="ll-svg{" h" if hidden else ""}" id="{pfx}" viewBox="0 0 {W} {H}" width="{min(maxw, W):.0f}" '
         f'height="{H * min(maxw, W) / W:.0f}" direction="ltr">',
         '<defs>'
         f'<marker id="{pfx}-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto">'
         '<path d="M0,0 L10,5 L0,10 z" fill="#c9cdf0"/></marker>'
         f'<marker id="{pfx}-ahp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
         '<path d="M0,0 L10,5 L0,10 z" fill="#fbbf24"/></marker></defs>']
    cy = Y0 + NH / 2
    # head cell
    hx = 30
    o.append(f'<text x="{hx + HEAD_W / 2}" y="{Y0 - 14}" class="ll-name">{esc(head)}</text>'
             f'<rect x="{hx}" y="{Y0}" width="{HEAD_W}" height="{NH}" rx="10" class="ll-cell"/>')
    o.append(f'<rect id="{pfx}-hh" x="{hx - 6}" y="{Y0 - 6}" width="{HEAD_W + 12}" height="{NH + 12}" rx="14" class="ll-ring h"/>')
    if n:
        o.append(f'<circle cx="{hx + HEAD_W / 2}" cy="{cy}" r="7" class="ll-dot"/>'
                 f'<path d="M{hx + HEAD_W / 2 + 8},{cy} L{_x(0) - 4},{cy}" class="ll-arrow" marker-end="url(#{pfx}-ah)"/>')
    else:
        o.append(f'<text x="{hx + HEAD_W / 2}" y="{cy + 9}" class="ll-nulltxt">NULL</text>')
    ad = []
    for i, v in enumerate(values):
        x = _x(i)
        o.append(f'<rect x="{x}" y="{Y0}" width="{NW_D + NW_N}" height="{NH}" rx="10" class="ll-node"/>'
                 f'<line x1="{x + NW_D}" y1="{Y0}" x2="{x + NW_D}" y2="{Y0 + NH}" class="ll-sep"/>'
                 f'<text x="{x + NW_D / 2}" y="{cy + 13}" class="ll-val">{esc(v)}</text>'
                 f'<text x="{x + NW_D / 2}" y="{Y0 + NH + 34}" class="ll-fld">data</text>'
                 f'<text x="{x + NW_D + NW_N / 2}" y="{Y0 + NH + 34}" class="ll-fld">next</text>')
        nx = x + NW_D + NW_N / 2
        if i + 1 < n:
            o.append(f'<circle cx="{nx}" cy="{cy + 14}" r="7" class="ll-dot"/>'
                     f'<path d="M{nx + 8},{cy + 14} C{nx + 60},{cy + 14} {_x(i + 1) - 50},{cy} {_x(i + 1) - 4},{cy}" '
                     f'class="ll-arrow" marker-end="url(#{pfx}-ah)"/>')
            ad.append(f'<text x="{nx}" y="{Y0 + 28}" class="ll-adn">{esc(addrs[i + 1])}</text>')
        else:
            o.append(f'<circle cx="{nx}" cy="{cy + 14}" r="7" class="ll-dot"/>'
                     f'<path d="M{nx + 8},{cy + 14} L{xnull - 6},{cy + 14}" class="ll-arrow" marker-end="url(#{pfx}-ah)"/>')
            ad.append(f'<text x="{nx}" y="{Y0 + 28}" class="ll-adn">NULL</text>')
        ad.append(f'<text x="{x + (NW_D + NW_N) / 2}" y="{Y0 + NH + 70}" class="ll-ad">{esc(addrs[i])}</text>')
        o.append(f'<rect id="{pfx}-hn{i}" x="{x - 7}" y="{Y0 - 7}" width="{NW_D + NW_N + 14}" height="{NH + 14}" rx="15" class="ll-ring h"/>'
                 f'<rect id="{pfx}-hd{i}" x="{x + 3}" y="{Y0 + 3}" width="{NW_D - 6}" height="{NH - 6}" rx="9" class="ll-ring2 h"/>'
                 f'<rect id="{pfx}-hx{i}" x="{x + NW_D + 3}" y="{Y0 + 3}" width="{NW_N - 6}" height="{NH - 6}" rx="9" class="ll-ring2 h"/>')
    if n:
        o.append(f'<text x="{xnull + 44}" y="{cy + 23}" class="ll-nulltxt">{esc(null_label)}</text>'
                 f'<rect id="{pfx}-null" x="{xnull - 2}" y="{cy - 10}" width="96" height="48" rx="12" class="ll-ring h"/>')
        o.append(f'<g id="{pfx}-ad" class="h">{"".join(ad)}</g>')
    for i in range(n + 1 if n else 0):
        mx = _x(i) + (NW_D + NW_N) / 2 if i < n else xnull + 44
        o.append(f'<g id="{pfx}-p{i}" class="h"><text x="{mx}" y="40" class="ll-mk">{esc(marker)}</text>'
                 f'<path d="M{mx},{50} L{mx},{(Y0 if i < n else cy + 4) - 8}" class="ll-mkarrow" marker-end="url(#{pfx}-ahp)"/></g>')
    o.append("</svg>")
    return "".join(o)


def console(pfx, tokens, label="פלט"):
    toks = " ".join(f'<span id="{pfx}-o{k}" class="h">{esc(t)}</span>' for k, t in enumerate(tokens))
    return f'<div class="ll-con" id="{pfx}"><span class="ll-conl">{label}</span><span class="ll-cono">{toks}</span></div>'


def var(pfx, name, values, hidden_first=True):
    vs = "".join(f'<b id="{pfx}-v{k}" class="h">{esc(v)}</b>' for k, v in enumerate(values))
    return (f'<div class="ll-var" id="{pfx}"><span class="ll-vn">{esc(name)}</span><span class="ll-eq">=</span>'
            f'<span class="ll-vv">{vs}</span></div>')


def c_list(values, body, field="data"):
    """C source: Item {int <field>; struct item *next}, the list built in the given order, then body (uses head)"""
    adds = "\n".join(f"    add(&head, {v});" for v in values)
    return f"""#include <stdio.h>
#include <stdlib.h>
typedef struct item {{ int {field}; struct item *next; }} Item;
static void add(Item **h, int v) {{
    Item *t = malloc(sizeof(Item)), **pp = h;
    t->{field} = v; t->next = NULL;
    while (*pp) pp = &(*pp)->next;
    *pp = t;
}}
int main(void) {{
    Item *head = NULL;
{adds}
    {{
{body}
    }}
    return 0;
}}
"""


def walk(values):
    """the traversal for (p = head; p; p = p->next): the node index p points to at each loop test (len = NULL)"""
    return list(range(len(values) + 1))


# ---------------------------------------------------------------- links(): a chain whose arrows can be rewired
def links(pfx, values, head="head", markers=(), dw=96, maxw=1000, hidden=False, skips=(), back=False, heads=(),
          start_hidden=(), start_shown=(), null_label="NULL"):
    """a list drawn like chain(), for animations that change pointers (insert, delete, reverse, build).
    markers: [(key, name)] pointer markers above the nodes: id {pfx}-<key><i>, i == len(values) is the NULL spot.
    Visible at start: {pfx}-n<i> node i, {pfx}-a<i> its next arrow (to node i+1, or to the NULL label for the last
    node), {pfx}-ha the head arrow (the NULL in the head cell when the list is empty), {pfx}-nl the trailing NULL label.
    Hidden at start: {pfx}-z<i> "NULL" written in node i's next cell, {pfx}-b<i> (back=True) arrow from node i back to
    node i-1 (under the nodes), {pfx}-s<i>-<j> (skips=[(i, j)]) arrow from node i to node j under the nodes,
    {pfx}-ha<k> (heads=[k]) head arrow to node k under the nodes, {pfx}-hz "NULL" in the head cell, {pfx}-x<i> node i
    crossed out (freed), {pfx}-hn<i> / {pfx}-hd<i> / {pfx}-hx<i> rings, {pfx}-hh ring on the head cell, markers.
    start_hidden / start_shown: id suffixes ("n0", "ha", "z1", "pv0", …) that start the other way."""
    n = len(values)
    W_N = dw + NW_N

    def X(i):
        return 30 + HEAD_W + GAP + i * (W_N + GAP)

    xnull = X(n) if n else 30 + HEAD_W + GAP
    W = xnull + 110
    H = 270 + (90 if (back or skips or heads) else 0)
    cy = Y0 + NH / 2
    hid0, shown0 = set(start_hidden), set(start_shown)

    def cls(suffix, default_hidden, base=""):
        h = (default_hidden and suffix not in shown0) or (not default_hidden and suffix in hid0)
        c = (base + (" h" if h else "")).strip()
        return f' class="{c}"' if c else ""

    sc = min(maxw, W) / W
    o = [f'<svg class="ll-svg{" h" if hidden else ""}" id="{pfx}" viewBox="0 0 {W} {H}" width="{W * sc:.0f}" '
         f'height="{H * sc:.0f}" direction="ltr">', _defs(pfx)]
    hx = 30
    o.append(f'<text x="{hx + HEAD_W / 2}" y="{Y0 - 14}" class="ll-name">{esc(head)}</text>'
             f'<rect x="{hx}" y="{Y0}" width="{HEAD_W}" height="{NH}" rx="10" class="ll-cell"/>'
             f'<rect id="{pfx}-hh" x="{hx - 6}" y="{Y0 - 6}" width="{HEAD_W + 12}" height="{NH + 12}" rx="14" class="ll-ring h"/>')
    if n:
        o.append(f'<g id="{pfx}-ha"{cls("ha", False)}><circle cx="{hx + HEAD_W / 2}" cy="{cy}" r="7" class="ll-dot"/>'
                 f'<path d="M{hx + HEAD_W / 2 + 8},{cy} L{X(0) - 4},{cy}" class="ll-arrow" marker-end="url(#{pfx}-ah)"/></g>'
                 f'<text id="{pfx}-hz" x="{hx + HEAD_W / 2}" y="{cy + 9}"{cls("hz", True, "ll-nulltxt")}>NULL</text>')
    else:
        o.append(f'<text id="{pfx}-ha" x="{hx + HEAD_W / 2}" y="{cy + 9}" class="ll-nulltxt">NULL</text>')
    for k in heads:
        ex = X(k) + W_N / 2
        o.append(f'<g id="{pfx}-ha{k}"{cls(f"ha{k}", True)}><circle cx="{hx + HEAD_W / 2}" cy="{cy}" r="7" class="ll-dot2"/>'
                 f'<path d="M{hx + HEAD_W / 2},{cy + 8} C{hx + HEAD_W / 2},{Y0 + NH + 80} {ex},{Y0 + NH + 80} {ex},{Y0 + NH + 6}" '
                 f'class="ll-arrow2" marker-end="url(#{pfx}-ahg)"/></g>')
    for i, v in enumerate(values):
        x = X(i)
        nx = x + dw + NW_N / 2
        o.append(f'<g id="{pfx}-n{i}"{cls(f"n{i}", False)}>'
                 f'<rect x="{x}" y="{Y0}" width="{W_N}" height="{NH}" rx="10" class="ll-node"/>'
                 f'<line x1="{x + dw}" y1="{Y0}" x2="{x + dw}" y2="{Y0 + NH}" class="ll-sep"/>'
                 f'<text x="{x + dw / 2}" y="{cy + 13}" class="ll-val">{esc(v)}</text></g>')
        if i + 1 < n:
            arrow = (f'<path d="M{nx + 8},{cy + 14} C{nx + 60},{cy + 14} {X(i + 1) - 50},{cy} {X(i + 1) - 4},{cy}" '
                     f'class="ll-arrow" marker-end="url(#{pfx}-ah)"/>')
        else:
            arrow = f'<path d="M{nx + 8},{cy + 14} L{xnull - 6},{cy + 14}" class="ll-arrow" marker-end="url(#{pfx}-ah)"/>'
        o.append(f'<g id="{pfx}-a{i}"{cls(f"a{i}", False)}><circle cx="{nx}" cy="{cy + 14}" r="7" class="ll-dot"/>{arrow}</g>'
                 f'<text id="{pfx}-z{i}" x="{nx}" y="{cy + 8}"{cls(f"z{i}", True, "ll-nullsm")}>NULL</text>')
        if back and i > 0:
            tx = X(i - 1) + W_N / 2
            o.append(f'<g id="{pfx}-b{i}"{cls(f"b{i}", True)}><circle cx="{nx}" cy="{cy + 14}" r="7" class="ll-dot2"/>'
                     f'<path d="M{nx},{cy + 22} C{nx},{Y0 + NH + 70} {tx},{Y0 + NH + 70} {tx},{Y0 + NH + 6}" '
                     f'class="ll-arrow2" marker-end="url(#{pfx}-ahg)"/></g>')
        o.append(f'<g id="{pfx}-x{i}" class="h"><rect x="{x}" y="{Y0}" width="{W_N}" height="{NH}" rx="10" class="ll-dead"/>'
                 f'<path d="M{x + 14},{Y0 + 10} L{x + W_N - 14},{Y0 + NH - 10} M{x + W_N - 14},{Y0 + 10} '
                 f'L{x + 14},{Y0 + NH - 10}" class="ll-cross"/></g>'
                 f'<rect id="{pfx}-hn{i}" x="{x - 7}" y="{Y0 - 7}" width="{W_N + 14}" height="{NH + 14}" rx="15" class="ll-ring h"/>'
                 f'<rect id="{pfx}-hd{i}" x="{x + 3}" y="{Y0 + 3}" width="{dw - 6}" height="{NH - 6}" rx="9" class="ll-ring2 h"/>'
                 f'<rect id="{pfx}-hx{i}" x="{x + dw + 3}" y="{Y0 + 3}" width="{NW_N - 6}" height="{NH - 6}" rx="9" class="ll-ring2 h"/>')
    for i, j in skips:
        sx, tx = X(i) + dw + NW_N / 2, X(j) + W_N / 2
        o.append(f'<g id="{pfx}-s{i}-{j}"{cls(f"s{i}-{j}", True)}><circle cx="{sx}" cy="{cy + 14}" r="7" class="ll-dot2"/>'
                 f'<path d="M{sx},{cy + 22} C{sx},{Y0 + NH + 80} {tx},{Y0 + NH + 80} {tx},{Y0 + NH + 6}" '
                 f'class="ll-arrow2" marker-end="url(#{pfx}-ahg)"/></g>')
    if n:
        o.append(f'<text id="{pfx}-nl" x="{xnull + 44}" y="{cy + 23}"{cls("nl", False, "ll-nulltxt")}>{esc(null_label)}</text>'
                 f'<rect id="{pfx}-null" x="{xnull - 2}" y="{cy - 10}" width="96" height="48" rx="12" class="ll-ring h"/>')
    for key, name in markers:
        for i in range(n + 1):
            mx = X(i) + W_N / 2 if i < n else xnull + 44
            o.append(f'<g id="{pfx}-{key}{i}"{cls(f"{key}{i}", True)}><text x="{mx}" y="40" class="ll-mk">{esc(name)}</text>'
                     f'<path d="M{mx},50 L{mx},{(Y0 if i < n else cy + 4) - 8}" class="ll-mkarrow" marker-end="url(#{pfx}-ahp)"/></g>')
    o.append("</svg>")
    return "".join(o)


def _defs(pfx):
    return ('<defs>'
            f'<marker id="{pfx}-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto">'
            '<path d="M0,0 L10,5 L0,10 z" fill="#c9cdf0"/></marker>'
            f'<marker id="{pfx}-ahg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            '<path d="M0,0 L10,5 L0,10 z" fill="#2dd4bf"/></marker>'
            f'<marker id="{pfx}-ahp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            '<path d="M0,0 L10,5 L0,10 z" fill="#fbbf24"/></marker></defs>')


# ---------------------------------------------------------------- ring(): a circular list
def ring(pfx, values, R=200, markers=(), inner=(), maxw=520, hidden=False, start=-90, skips=()):
    """a circular list: nodes on a circle clockwise from the top (start angle, degrees), each pointing to the next and
    the last back to the first (one node: a loop to itself). markers: [(key, name)] pointer labels outside the circle;
    inner: [(key, name)] labels inside it (a second pointer on the same node). Ids: {pfx}-<key><i> marker (hidden),
    {pfx}-hn<i> ring around node i (hidden), {pfx}-x<i> node i dimmed and crossed (hidden), {pfx}-n<i> node i and
    {pfx}-a<i> its arrow to i+1 (visible), {pfx}-s<i>-<j> (skips) arrow i -> j inside the circle (hidden)."""
    import math
    n = len(values)
    r, PAD = 44, 125
    S = 2 * (R + PAD)
    c = S / 2
    ang = [math.radians(start + 360 * i / n) for i in range(n)]
    pts = [(c + R * math.cos(a), c + R * math.sin(a)) for a in ang]
    sc = min(maxw, S) / S
    o = [f'<svg class="ll-svg{" h" if hidden else ""}" id="{pfx}" viewBox="0 0 {S} {S}" width="{S * sc:.0f}" '
         f'height="{S * sc:.0f}" direction="ltr">', _defs(pfx)]

    def chord(i, j, bulge):
        (x1, y1), (x2, y2) = pts[i], pts[j]
        if i == j:          # one node pointing to itself: a loop outside the circle
            ux, uy = (x1 - c) / R, (y1 - c) / R
            px, py = -uy, ux
            a = (x1 + (ux + px) * r * .72, y1 + (uy + py) * r * .72)
            b = (x1 + (ux - px) * r * .72, y1 + (uy - py) * r * .72)
            return (f'M{a[0]:.1f},{a[1]:.1f} C{a[0] + ux * 90 + px * 40:.1f},{a[1] + uy * 90 + py * 40:.1f} '
                    f'{b[0] + ux * 90 - px * 40:.1f},{b[1] + uy * 90 - py * 40:.1f} {b[0]:.1f},{b[1]:.1f}')
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy)
        ux, uy = dx / L, dy / L
        sx, sy = x1 + ux * (r + 4), y1 + uy * (r + 4)
        ex, ey = x2 - ux * (r + 6), y2 - uy * (r + 6)
        mx, my = (sx + ex) / 2, (sy + ey) / 2
        ox, oy = mx - c, my - c
        ol = math.hypot(ox, oy) or 1
        return f'M{sx:.1f},{sy:.1f} Q{mx + ox / ol * bulge:.1f},{my + oy / ol * bulge:.1f} {ex:.1f},{ey:.1f}'

    for i in range(n):
        o.append(f'<path id="{pfx}-a{i}" d="{chord(i, (i + 1) % n, 18 if n > 2 else 40)}" class="ll-arrow" '
                 f'marker-end="url(#{pfx}-ah)"/>')
    for i, j in skips:
        o.append(f'<path id="{pfx}-s{i}-{j}" d="{chord(i, j, -30)}" class="ll-arrow2 h" marker-end="url(#{pfx}-ahg)"/>')
    for i, v in enumerate(values):
        x, y = pts[i]
        o.append(f'<g id="{pfx}-n{i}"><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="ll-node"/>'
                 f'<text x="{x:.1f}" y="{y + 13:.1f}" class="ll-val">{esc(v)}</text></g>'
                 f'<g id="{pfx}-x{i}" class="h"><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="ll-dead"/>'
                 f'<path d="M{x - 24:.1f},{y - 24:.1f} L{x + 24:.1f},{y + 24:.1f} M{x + 24:.1f},{y - 24:.1f} '
                 f'L{x - 24:.1f},{y + 24:.1f}" class="ll-cross"/></g>'
                 f'<circle id="{pfx}-hn{i}" cx="{x:.1f}" cy="{y:.1f}" r="{r + 9}" class="ll-ring h"/>')
    for keys, s in ((markers, 1), (inner, -1)):
        for key, name in keys:
            for i in range(n):
                x, y = pts[i]
                ux, uy = math.cos(ang[i]), math.sin(ang[i])
                ax, ay = x + s * ux * (r + 46), y + s * uy * (r + 46)
                bx, by = x + s * ux * (r + 8), y + s * uy * (r + 8)
                tx, ty = x + s * ux * (r + 76), y + s * uy * (r + 76) + 10
                o.append(f'<g id="{pfx}-{key}{i}" class="h"><text x="{tx:.1f}" y="{ty:.1f}" class="ll-mk ll-mks">'
                         f'{esc(name)}</text><path d="M{ax:.1f},{ay:.1f} L{bx:.1f},{by:.1f}" class="ll-mkarrow" '
                         f'marker-end="url(#{pfx}-ahp)"/></g>')
    o.append("</svg>")
    return "".join(o)


def cells(pfx, values, name="", hidden_vals=True, w=78, idx=True):
    """an array as a row of cells (LTR): its name, then cells with the index under each. Value k is {pfx}-v<k>
    (hidden at start when hidden_vals), {pfx}-c<k> a ring on cell k (hidden)."""
    hv = ' class="h"' if hidden_vals else ""
    cs = "".join(f'<span class="ll-cell2" style="min-width:{w}px"><b id="{pfx}-v{k}"{hv}>{esc(v)}</b>'
                 f'<em id="{pfx}-c{k}" class="ll-cring h"></em>{f"<i class=ll-ix>{k}</i>" if idx else ""}</span>'
                 for k, v in enumerate(values))
    nm = f'<span class="ll-vn">{esc(name)}</span>' if name else ""
    return f'<div class="ll-arr" id="{pfx}">{nm}{cs}</div>'
