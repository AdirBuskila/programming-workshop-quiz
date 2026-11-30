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
