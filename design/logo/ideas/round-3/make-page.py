import base64,json
from tiles import *
G=dict(g=96,r=236,m=24); GAP=.08; WG=.36
WD={'M':1.15}
P={k:pth(letter(k,1000*WD.get(k,1),**G)) for k in 'SNOMAYK'}
json.dump(P,open('letter-paths.json','w'))
def L(k,cls,x,extra=''): w=WD.get(k,1); return f'<svg class="{cls}" style="left:{x:.3f}em;width:{w}em{extra}" viewBox="0 0 {w*1000:.0f} 1000"><path d="{P[k]}"/></svg>'
CSS='';n=0
def kf(name,steps): return '@keyframes '+name+'{'+''.join(f'{p}%{{{s}}}' for p,s in steps)+'}'
def logo(kind,label='Som Nayak'):
    """still picture = final state; class 'go' plays it once"""
    global CSS,n; n+=1; u=f'k{n}'; rest=''
    if kind=='tile':
        x=1+GAP;pos=[]
        for c in 'OM': pos.append((c,x));x+=WD.get(c,1)+GAP
        nx=x-GAP+WG; x=nx+1+GAP
        for c in 'AYAK': pos.append((c,x)); x+=1+GAP
        tot=x-GAP
        om=''.join(L(c,'w',p-1) for c,p in pos[:2]); ay=''.join(L(c,'t',p-nx-1) for c,p in pos[2:])
        rest=f'<span class="a" style="left:1em;width:{nx-WG-1:.3f}em">{om}</span><span class="b t" style="left:{nx+1:.3f}em;width:{tot-nx-1:.3f}em">{ay}</span>'
    else:
        nx=1+GAP
        if kind=='sans': tot=nx+1+.42+4.89; rest=f'<span class="b tx" style="left:{nx+1.42:.3f}em;width:4.95em">Som Nayak</span>'
        else:
            a,x1=ant('SOM',0,1000,'var(--l)'); b,x2=ant('NAYAK',x1+330,1000,T); tot=nx+1+.42+x2/1000
            rest=f'<svg class="b" style="left:{nx+1.42:.3f}em;width:{x2/1000:.3f}em" viewBox="0 0 {x2:.0f} 1000">{a}{b}</svg>'
    c1=(tot-1)/2; c2=(tot-(2+GAP))/2          # alone in the middle, then the pair in the middle
    f='rotate3d(1,1,0,180deg)'; e='animation-timing-function:cubic-bezier(.6,0,.2,1);'; pv='perspective(5em) '
    t=lambda d,r='rotate3d(1,1,0,0deg)':f'transform:translateX({d:.3f}em) {pv}{r};'
    CSS+=kf(u+'s',[(0,f'opacity:0;transform:translateX({c1:.3f}em) scale(.94);animation-timing-function:ease-out;'),(12,f'opacity:1;transform:translateX({c1:.3f}em);'),(18,f'transform:translateX({c1:.3f}em);{e}'),(50,f'transform:translateX({c2:.3f}em);'),(58,f'transform:translateX({c2:.3f}em);{e}'),('86','transform:none;'),(100,'transform:none;')])
    CSS+=kf(u+'n',[(0,'visibility:hidden;'+t(c1-nx,f)),(17.9,'visibility:hidden;'+t(c1-nx,f)),(18,'visibility:visible;color:var(--l);'+t(c1-nx,f)+e),(30,'color:var(--l);'),(38,'color:#3aaea5;'),(50,t(c2+1+GAP-nx)),(58,t(c2+1+GAP-nx)+e),(86,t(0)),(100,t(0))])
    CSS+=kf(u+'a',[(0,f'clip-path:inset(0 100% 0 0);transform:translateX({c2:.3f}em)'),(58,f'clip-path:inset(0 100% 0 0);transform:translateX({c2:.3f}em);{e}'),(86,'clip-path:inset(0 0 0 0);transform:none'),(100,'clip-path:inset(0 0 0 0);transform:none')])
    d=(c2+1+GAP-nx)
    CSS+=kf(u+'b',[(0,f'clip-path:inset(-10% 100% -30% 0);transform:translateX({d:.3f}em)'),(58,f'clip-path:inset(-10% 100% -30% 0);transform:translateX({d:.3f}em);{e}'),(86,'clip-path:inset(-10% -5% -30% 0);transform:none'),(100,'clip-path:inset(-10% -5% -30% 0);transform:none')])
    CSS+=''.join(f'.go.{u} .{c}{{animation:{u}{c} 3.6s both}}' for c in 'snab')
    return f'<span class="lg {u}" role="img" aria-label="{label}" style="width:{tot:.3f}em;--n:{tot:.3f}">{rest}{L("N","n t",nx)}{L("S","s w",0)}</span>'
A,B_,C_=logo('tile'),logo('sans'),logo('tall')
pair=f'<svg role="img" aria-label="SN" viewBox="0 0 2080 1000"><path fill="var(--l)" d="{P["S"]}"/><path fill="#3aaea5" transform="translate(1080)" d="{P["N"]}"/></svg>'
ico=lambda z:f'<svg aria-hidden="true" width="{z}" height="{z}" viewBox="0 0 1000 1000"><path fill="#3aaea5" d="{P["S"]}"/></svg>'
fnt=base64.b64encode(open('../../../../node_modules/@fontsource-variable/instrument-sans/files/instrument-sans-latin-wght-normal.woff2','rb').read()).decode()
btn='<button type="button">Play again</button>'
H=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Som Nayak logo, refined</title><style>
@font-face{{font-family:Inst;src:url(data:font/woff2;base64,{fnt}) format("woff2");font-weight:400 700}}
*{{box-sizing:border-box;margin:0}}:root{{color-scheme:dark}}
body{{background:#000;color:#eef2ee;--l:#eef2ee;font:17px/1.5 Inst,system-ui,sans-serif;padding:56px 24px 96px;max-width:1080px;margin:auto;overflow-x:clip}}svg{{display:block}}
h1{{font-size:clamp(30px,5vw,44px);line-height:1.1;letter-spacing:-.03em;font-weight:600}}h2{{font-size:24px;letter-spacing:-.02em;font-weight:600;line-height:1.2}}h2 b{{color:#3aaea5;font-weight:600;margin-right:.35em}}
p{{color:#a7bdb8;max-width:35em;margin-top:12px;text-wrap:pretty}}section{{margin-top:88px}}
button{{font:600 15px/1 Inst,sans-serif;color:#eef2ee;background:#133533;border:0;border-radius:99px;height:46px;padding:0 20px;cursor:pointer}}button:active{{transform:scale(.96)}}button:focus-visible{{outline:2px solid #3aaea5;outline-offset:4px}}
.lg{{display:block;position:relative;height:1em;line-height:1}}.lg svg,.lg span{{position:absolute;top:0;height:1em}}.lg path{{fill:currentColor}}.lg .b>path[fill]{{fill:attr(fill)}}
.w{{color:var(--l)}}.t{{color:#3aaea5}}.tx{{font-weight:600;letter-spacing:-.04em;white-space:nowrap;color:var(--l)}}.tx{{font-size:1em}}
.st{{container-type:inline-size;overflow-x:clip;padding:clamp(64px,13vw,136px) 0}}.st .lg{{font-size:min(104px,calc(100cqw / var(--n)));margin:auto}}
.opt .st{{padding:clamp(40px,7vw,72px) 0}}.opt .lg{{font-size:min(84px,calc(100cqw / var(--n)))}}
.use{{display:grid;grid-template-columns:1.6fr 1fr 1fr;gap:12px;margin-top:28px}}.use>div{{min-width:0;border-radius:20px;min-height:132px;display:flex;align-items:center;justify-content:center;gap:22px;padding:20px;background:#0b1514}}
.use .wh{{background:#fff;--l:#0b1211}}.wh svg{{height:56px;max-width:100%}}
.bar{{display:flex;align-items:center;width:100%;max-width:380px;height:50px;border-radius:99px;background:#14211f;padding:0 18px 0 20px;font-size:14px;gap:20px}}.mk{{display:flex;align-items:center;gap:10px;margin-right:auto;font-weight:600;font-size:15px;letter-spacing:-.02em;white-space:nowrap}}.mk svg{{height:20px;width:41.6px}}
@media(max-width:700px){{body{{padding:36px 20px 64px}}.use{{grid-template-columns:1fr 1fr}}.use>div:first-child{{grid-column:1/-1}}section{{margin-top:64px}}.bar{{gap:14px;padding:0 14px 0 16px}}}}
@media(prefers-reduced-motion:reduce){{.lg *{{animation:none!important}}}}
%%CSS%%</style></head><body>
<header><h1>Same tile, flipped</h1><p>The S turns over once and becomes the N. Then the two move apart and your name opens between them. It plays once and stays still.</p></header>
<div class="st">{A}</div>{btn}
<section><h2>What I refined</h2><p>Corners are rounder, all the bars have the same thickness, and the ends of the cuts are softened so nothing looks sharp. Every letter of your name is now a tile with one to three cuts. Only the M is a little wider.</p></section>
<section><h2>The lettering for your name</h2><p>Three ways to write it. I prefer number 1 for large sizes, because then the logo and the name are one thing.</p></section>
<section class="opt" style="margin-top:56px"><h2><b>1</b>Your own letters</h2><p>Drawn from the tile. Nobody else has them.</p><div class="st">{logo("tile")}</div>{btn}</section>
<section class="opt"><h2><b>2</b>The website’s letters</h2><p>The logo speaks and the name stays quiet. This is the lettering your website already uses.</p><div class="st">{B_}</div>{btn}</section>
<section class="opt"><h2><b>3</b>Tall and tight</h2><p>The capitals in your menu bar today, which you chose in the questionnaire.</p><div class="st">{C_}</div>{btn}</section>
<section><h2>In use</h2><p>In the menu bar, as the browser tab icon, and on white. The drawn letters clog up when they are tiny, so small places use the SN pair with plain lettering, or one tile on its own.</p><div class="use"><div><div class="bar"><b class="mk">{pair}Som Nayak</b><span>Me</span><span>Life</span><span>Work</span></div></div><div>{ico(64)}{ico(32)}{ico(16)}</div><div class="wh">{pair}</div></div></section>
<script>
const play=l=>{{l.classList.remove('go');void l.offsetWidth;l.classList.add('go')}};
document.querySelectorAll('button').forEach(b=>b.onclick=()=>play(b.previousElementSibling.querySelector('.lg')));
const seen=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{seen.unobserve(e.target);play(e.target)}}}}),{{threshold:.6}});
document.querySelectorAll('.lg').forEach(l=>seen.observe(l));
</script></body></html>'''
H=H.replace('.lg .b>path[fill]{fill:attr(fill)}','').replace('%%CSS%%',CSS)
H=H.replace('.lg path{fill:currentColor}','.lg path:not([fill]){fill:currentColor}')
open('index.html','w',encoding='utf-8').write(H)
