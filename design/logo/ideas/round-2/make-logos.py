import math,sys,json
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
W,T='var(--l)','#3aaea5'
n=0
def uid():
    global n; n+=1; return f'u{n}'
def block(x,w,cuts,fill,r=130,g=46,H=1000):
    """rounded block with slits. cut=(x0,y0,x1,y1) centre line, round inner end"""
    i=uid(); c=''.join(f'<line x1="{x+a}" y1="{b}" x2="{x+e}" y2="{f}"/>' for a,b,e,f in cuts)
    return f'<mask id="{i}"><rect x="{x-50}" y="-50" width="{w+100}" height="{H+100}" fill="#fff"/><g stroke="#000" stroke-width="{g}" stroke-linecap="round">{c}</g></mask><rect x="{x}" width="{w}" height="{H}" rx="{r}" fill="{fill}" mask="url(#{i})"/>'
def bS(x,w,f,g=46,r=130,s=150): return block(x,w,[(s+g/2,333,w+99,333),(-99,667,w-s-g/2,667)],f,r,g)
def bM(x,w,f,g=46,r=130,s=150): return block(x,w,[(w/3,s+g/2,w/3,1099),(2*w/3,s+g/2,2*w/3,1099)],f,r,g)
def bN(x,w,f,g=46,r=130,s=150): return block(x,w,[(w/3,s+g/2,w/3,1099),(2*w/3,-99,2*w/3,1000-s-g/2)],f,r,g)
def bO(x,w,f,g=46,r=130,s=150,cut=True): return block(x,w,[(w/2,s+80,w/2,1000-s-80)] if cut else [],f,r,g)
def sv(b,x,y,w,h): return f'<svg viewBox="{x} {y} {w} {h}">{b}</svg>'
def cres(cx,cy,R,r,d,ang,f):
    i=uid(); a=math.radians(ang)
    return f'<mask id="{i}"><circle cx="{cx}" cy="{cy}" r="{R}" fill="#fff"/><circle cx="{cx+d*math.cos(a):.1f}" cy="{cy+d*math.sin(a):.1f}" r="{r}" fill="#000"/></mask><circle cx="{cx}" cy="{cy}" r="{R}" fill="{f}" mask="url(#{i})"/>'
def moonS(R,r,d,ang,c,dx=0): return cres(-dx,-c,R,r,d,ang,W)+cres(dx,c,R,r,d,ang+180,T)
def poly(P,r):
    o=f'M{P[0][0]} {P[0][1]}'
    for a,b,c in zip(P,P[1:],P[2:]):
        def to(p,q,m):
            L=math.dist(p,q); m=min(m,L/2); return p[0]+(q[0]-p[0])*m/L,p[1]+(q[1]-p[1])*m/L
        s,e=to(b,a,r),to(b,c,r); o+=f'L{s[0]:.0f} {s[1]:.0f}Q{b[0]} {b[1]} {e[0]:.0f} {e[1]:.0f}'
    return o+f'L{P[-1][0]} {P[-1][1]}'
def line(P,r,w,f): return f'<path d="{poly(P,r)}" fill="none" stroke="{f}" stroke-width="{w}" stroke-linecap="round"/>'

f=TTFont(sys.argv[1]);gs=f.getGlyphSet();cm=f.getBestCmap()
def bb(c):
    p=BoundsPen(gs);gs[cm[ord(c)]].draw(p);return p.bounds
def ant(t,x,H,fill,y=1000,g=.1):
    K=H/bb('M')[3];o=''
    for c in t:
        x0,_,x1,_=bb(c);p=SVGPathPen(gs,lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'));gs[cm[ord(c)]].draw(TransformPen(p,(K,0,0,-K,x-x0*K,y)));o+=f'<path fill="{fill}" d="{p.getCommands()}"/>';x+=(x1-x0)*K+g*H
    return o,x-g*H
def tile(k,x,fl,g=100): return block(x,1000,[(230,333,1099,333),(-99,667,770,667)] if k=='S' else [(333,230,333,1099),(667,-99,667,770)],fl,230,g)
half=lambda x,y,sw,fl:f'<path d="M{x} {y}a250 250 0 0 {sw} 0 500z" fill="{fl}"/>'
arch=lambda x:f'<path d="M{x} 1000V250a250 250 0 0 1 500 0V1000z" fill="{W}"/>'
G=56
R={}
sq=lambda b,cx,cy,z:f'<svg viewBox="{cx-z/2:.0f} {cy-z/2:.0f} {z} {z}">{b}</svg>'
def add(k,mark,vb,icon):
    # menu version: icon + the site's own two-colour name
    x,y,w,h=vb; a1,x1=ant('SOM',0,1000,W); a2,x2=ant('NAYAK',x1+330,1000,T)
    R[k]=dict(mark=f'<svg viewBox="{x} {y} {w} {h}">{mark}</svg>',icon=icon,name=f'<svg viewBox="0 0 {x2:.0f} 1000">{a1}{a2}</svg>')
hs=lambda a,b:half(250,0,0,a)+half(250,500,1,b)
m=hs(W,W)+f'<rect x="{500+G}" width="500" height="1000" rx="250" fill="{T}"/>'+arch(1000+2*G)+arch(1500+3*G)
add('half',m,(0,0,2000+3*G,1000),sq(hs(W,T),250,500,1120))
m=bS(0,430,W,50,150)+bO(486,430,T,50,150)+bM(972,580,W,50,150)
add('cut',m,(0,0,1552,1000),sq(block(0,760,[(235,333,859,333),(-99,667,525,667)],T,190,84),380,500,1160))
P=(250,212,118,28,212,22)
add('moon',moonS(*P),(-330,-470,660,940),sq(moonS(*P),0,0,1040))
add('flip',tile('S',0,W)+tile('N',1080,T),(0,0,2080,1000),sq(tile('S',0,W)+tile('N',1080,T),1040,500,2300))
# quiet: only the top of the name shows
a,x=ant('SOM',0,1000,W); i=uid()
add('quiet',f'<clipPath id="{i}"><rect x="-10" y="-10" width="{x+20:.0f}" height="600"/></clipPath><g clip-path="url(#{i})">{a}</g><rect y="650" width="{x:.0f}" height="74" rx="37" fill="{T}"/>',(0,0,round(x),724),sq(a,x/2,500,1500))
json.dump(R,open('r.json','w'))
h='<!doctype html><meta charset=utf-8><style>body{margin:0;background:#000;--l:#eef2ee}div{display:flex;gap:44px;align-items:center;padding:16px 24px}.m svg{height:150px}.i svg{height:100px}.s svg{height:32px}.t svg{height:16px}</style>'
for k,v in R.items(): h+=f'<div><span class=m>{v["mark"]}</span><span class=i>{v["icon"]}</span><span class=s>{v["icon"]}</span><span class=t>{v["icon"]}</span><span class=s>{v["name"]}</span></div>'
open('index.html','w',encoding='utf-8').write(h)
