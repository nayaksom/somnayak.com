"""Draws the logos of Som Nayak and WallD and writes every file in out/.

Each letter is one rounded tile, 1000 units tall, with a few cuts in it.
    pip install shapely pymupdf pillow
    python design/logo/make.py          makes design/logo/out/
    python design/logo/make.py --site   also updates the site: src/data/logo.ts and public/favicon.svg, apple-touch-icon.png
"""
import json, sys
from pathlib import Path
import pymupdf
from PIL import Image
from shapely import affinity
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

HERE = Path(__file__).parent; OUT = HERE / 'out'; SITE = HERE.parent.parent
TEAL, INK, NIGHT = '#3aaea5', '#eef2ee', '#0b1211'          # NIGHT replaces INK on white
H, CUT, CORNER, SOFT, GAP, SPACE = 1000, 140, 260, 24, 120, 420   # height, cut width, corner radius, softened cut ends, letter gap, word gap
BAR = (H - 2 * CUT) / 3                                     # every bar has this thickness

# ---------- shapes ----------
def tile(w):
    r = min(CORNER, w / 2 - .01); return box(r, r, w - r, H - r).buffer(r, quad_segs=32)
def corners(w, radii):                                      # a tile with its own radius for each corner: tl, tr, br, bl
    p = box(0, 0, w, H)
    for (x, y, sx, sy), q in zip(((0, 0, 1, 1), (w, 0, -1, 1), (w, H, -1, -1), (0, H, 1, -1)), radii):
        p = p.difference(Polygon([(x, y), (x + sx * q, y), (x + sx * q, y + sy * q), (x, y + sy * q)]).difference(Point(x + sx * q, y + sy * q).buffer(q, quad_segs=48)))
    return p
def slit(*pts): return LineString(pts).buffer(CUT / 2, quad_segs=16)
def carve(p, *cuts): return p.difference(unary_union(cuts)).buffer(-SOFT, quad_segs=16).buffer(SOFT, quad_segs=16)

def letters():
    g, b = CUT, BAR; e = g / 2; far = 200
    a1, a2 = b + e, 2 * b + 1.5 * g                         # the two cut lines that split a tile in three
    s = b * .92 + e                                         # where a cut stops
    mw = 1150; mb = (mw - 2 * g) / 3; m1, m2 = mb + e, 2 * mb + 1.5 * g; ms = min(b, mb) * .92 + e
    M = carve(tile(mw), slit((m1, ms), (m1, H + far)), slit((m2, ms), (m2, H + far)))
    L = tile(760)
    hole = box(400, -300, 1060, 640).difference(Polygon([(400, 640), (510, 640), (510, 530), (400, 530)]).difference(Point(510, 530).buffer(110, quad_segs=48)))
    return {
        'S': (carve(tile(H), slit((s, a1), (H + far, a1)), slit((-far, a2), (H - s, a2))), H),
        'O': (carve(tile(H), slit((500, s), (500, H - s))), H),
        'M': (M, mw),
        'N': (carve(tile(H), slit((a1, s), (a1, H + far)), slit((a2, -far), (a2, H - s))), H),   # the S, mirrored over its diagonal
        'A': (carve(tile(H), slit((500, s), (500, H * .52)), slit((500, H * .52 + b * .72 + g), (500, H + far))), H),
        'Y': (carve(tile(H), slit((500, -far), (500, a2 - b * .72 - g)), slit((-far, a2), (H - s, a2))), H),
        'K': (carve(tile(H), slit((a1, -far), (a1, 500 - b * .5)), slit((a1, 500 + b * .5), (a1, H + far)),
                    Polygon([(H - b * 1.05, 500), (H + 60, 500 - g * 1.5), (H + 60, 500 + g * 1.5)]).buffer(g * .3, quad_segs=16)), H),
        'W': (affinity.scale(M, 1, -1, origin=(mw / 2, 500)), mw),                              # the M, upside down
        'L': (carve(L, hole), 760),
        'D': (carve(corners(H, (70, 430, 430, 70)), slit((500, s), (500, H - s))), H),
    }
def path(p):
    p = p.simplify(.6); o = ''
    for poly in (p.geoms if p.geom_type == 'MultiPolygon' else [p]):
        for ring in [poly.exterior, *poly.interiors]:
            q = []
            for a, b in ring.coords:
                z = (round(a), round(b))
                if not q or z != q[-1]: q.append(z)
            if q[-1] == q[0]: q.pop()
            o += f'M{q[0][0]} {q[0][1]}l' + ' '.join(f'{b[0]-a[0]} {b[1]-a[1]}' for a, b in zip(q, q[1:])) + 'z'
    return o.replace(' -', '-')
SHAPE = {k: (path(p), w) for k, (p, w) in letters().items()}

def row(word, tight=()):                                    # [(letter, x, width)], total width
    x, o = 0, []
    for i, c in enumerate(word):
        if c == ' ': x += SPACE - GAP; continue
        w = SHAPE[c][1]; o.append((c, x, w)); x += w + (90 if i in tight else GAP)
    return o, o[-1][1] + o[-1][2]
SOM, SOM_W = row('SOM NAYAK'); WALLD, WALLD_W = row('WALLD', tight=(2,))

# ---------- drawings ----------
def svg(body, w, h, css=''): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}">{css}{body}</svg>'
def word(items, teal, ink, classes=False):
    return ''.join(f'<g transform="translate({x:.0f})"><path{f" class=t{i}" if classes else ""} fill="{TEAL if i in teal else ink}" d="{SHAPE[c][0]}"/></g>' for i, (c, x, w) in enumerate(items)).replace('class=t', 'class="t').replace(' fill', '" fill' if classes else ' fill')
def image(s, w, h):
    d = pymupdf.open(stream=s.encode(), filetype='svg'); p = d[0]; z = 4 * w / p.rect.width
    m = p.get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=True)
    return Image.frombytes('RGBA', (m.width, m.height), m.samples).resize((w, h), Image.LANCZOS)
def save(name, s, png=None):
    (OUT / f'{name}.svg').write_text(s, encoding='utf-8', newline='\n')
    if png: image(s, *png).save(OUT / f'{name}.png', optimize=True)

START = [0, 1.4, 1.7, 0, 1.9, 2.03, 2.16, 2.29]             # seconds; each letter waits until the N has moved past
TURN = '@keyframes t{0%{opacity:0;transform:scaleX(0)}25%{opacity:1}}'
def motion_som(ink):
    n = SOM[3][1]; a = 1000 + GAP - n; f = lambda k: f'rotate(45deg) scaleY({k}) rotate(-45deg)'
    t = ''.join(f'.t{i}{{transform-origin:0 0;animation:t .6s {START[i]}s cubic-bezier(.2,.7,.2,1) both}}' for i in (1, 2, 4, 5, 6, 7))
    return (f'<style>@media(prefers-reduced-motion:no-preference){{{t}.t3{{transform-origin:500px 500px;animation:f 1.75s .3s both}}}}{TURN}'
            f'@keyframes f{{0%{{fill:{ink};transform:translateX({-n}px) {f(-1)};animation-timing-function:cubic-bezier(.6,0,.2,1)}}22%{{fill:{ink}}}30%{{fill:{TEAL}}}'
            f'50%{{transform:translateX({a}px) {f(1)}}}56%{{transform:translateX({a}px) {f(1)};animation-timing-function:cubic-bezier(.5,0,.2,1)}}100%{{transform:translateX(0) {f(1)}}}}}</style>')
def motion_walld():
    t = ''.join(f'.t{i}{{transform-origin:0 0;animation:t .6s {.75 + i * .16:.2f}s cubic-bezier(.2,.7,.2,1) both}}' for i in (1, 2, 3, 4))
    return f'<style>@media(prefers-reduced-motion:no-preference){{{t}.t0{{transform-origin:575px 500px;animation:w .8s .3s cubic-bezier(.6,0,.2,1) both}}}}{TURN}@keyframes w{{0%{{transform:scaleY(-1)}}}}</style>'
def icon(c, r):
    d, w = SHAPE[c]; return svg(f'<rect width="1000" height="1000" rx="{r}"/><path fill="{TEAL}" transform="translate({500 - w * .33:.0f} 170) scale(.66)" d="{d}"/>', 1000, 1000)

# ---------- Google Workspace: two centred rows on a black plate ----------
# Google wants exactly 320 x 132 (other sizes get stretched) and does not allow animation.
# The plate keeps the white letters readable on Google's light pages.
def google():
    lead, pad = 170, 290; (r1, w1), (r2, w2) = row('SOM'), row('NAYAK'); k = 132 / (2 * H + lead + 2 * pad); left = (320 / k - w2) / 2
    put = lambda items, x, y, ink: f'<g transform="translate({x:.0f} {y})">{word(items, (), ink)}</g>'
    return svg(f'<rect width="320" height="132" rx="34"/><g transform="scale({k:.6f})">{put(r1, left + (w2 - w1) / 2, pad, INK)}{put(r2, left, pad + H + lead, TEAL)}</g>', 320, 132)

def main():
    OUT.mkdir(exist_ok=True)
    for bg, ink in (('dark', INK), ('light', NIGHT)):
        for name, items, w, teal, css in (('som-nayak', SOM, SOM_W, range(3, 8), motion_som(ink)), ('walld', WALLD, WALLD_W, [4], motion_walld())):
            save(f'{name}-on-{bg}', svg(word(items, teal, ink), w, H), (2000, round(2000 * H / w)))
            save(f'{name}-on-{bg}-animated', svg(word(items, teal, ink, True), w, H, css))
    for n in 'SW': save(f'icon-{n.lower()}', icon(n, 235), (1024, 1024)); image(icon(n, 0), 1024, 1024).save(OUT / f'icon-{n.lower()}-square.png', optimize=True)
    save('google-workspace', google(), (320, 132))
    if '--site' in sys.argv: site()
def logo_ts():
    return ('// The letters of the logo. Every one is the same rounded tile with a few cuts, 1000 units tall.\n// Made by design/logo/make.py --site\n'
            'export const shapes: Record<string, string> = ' + json.dumps({c: SHAPE[c][0] for c in 'SOMNAYK'}, indent=2) + f';\nexport const width = {SOM_W / 1000};\n'
            'export const letters = ' + json.dumps([dict(c=c, x=x / 1000, w=w / 1000 if w % 1000 else w // 1000) for c, x, w in SOM]) + ';\n')
def site():
    fav = lambda r: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="{r}"/><path fill="{TEAL}" transform="translate(11 11) scale(.042)" d="{SHAPE["S"][0]}"/></svg>\n'
    (SITE / 'src/data/logo.ts').write_text(logo_ts(), encoding='utf-8', newline='\n')
    (SITE / 'public/favicon.svg').write_text(fav(15), encoding='utf-8', newline='\n'); image(fav(0), 180, 180).save(SITE / 'public/apple-touch-icon.png')
if __name__ == '__main__': main()
