import json,sys,base64
d=json.load(open('r.json'));fnt=base64.b64encode(open(sys.argv[2],'rb').read()).decode()
T=[('half','Half circles','Every letter starts from the same half circle. Two halves make the S, and it works alone as a symbol.'),
('moon','Two moons','Som is an old Sanskrit word for the moon. Two crescents, turned towards each other, make your S. A small hint of home, only if you know it.'),
('cut','A few cuts','Three solid blocks. Five thin cuts turn them into your name, and nothing is added.'),
('flip','Same tile, flipped','S and N are the same tile. Flip it and one initial becomes the other.')]
L=lambda s,t:s.replace('<svg ',f'<svg role="img" aria-label="{t}" ',1)
H=lambda s:s.replace('<svg ','<svg aria-hidden="true" ',1)
h=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Som Nayak logo ideas</title><style>
@font-face{{font-family:Inst;src:url(data:font/woff2;base64,{fnt}) format("woff2");font-weight:400 700}}
*{{box-sizing:border-box;margin:0}}:root{{color-scheme:dark}}
body{{background:#000;color:#eef2ee;--l:#eef2ee;font:17px/1.5 Inst,system-ui,sans-serif;padding:56px 24px 96px;max-width:1040px;margin:auto}}svg{{display:block}}
h1{{font-size:clamp(30px,5vw,44px);line-height:1.1;letter-spacing:-.03em;font-weight:600}}p{{color:#a7bdb8;max-width:34em;margin-top:12px;text-wrap:pretty}}
section{{margin-top:104px}}h2{{font-size:24px;letter-spacing:-.02em;font-weight:600;line-height:1.2}}h2 b{{color:#3aaea5;font-weight:600;margin-right:.35em}}
.big{{display:grid;place-items:center;padding:clamp(56px,11vw,120px) 0}}.big svg{{height:clamp(120px,24vw,240px);max-width:100%}}
.use{{display:grid;grid-template-columns:1.5fr 1fr 1fr;gap:12px;margin-top:20px}}.use>div{{border-radius:20px;min-height:116px;display:flex;align-items:center;justify-content:center;gap:20px;padding:20px;background:#0b1514}}
.nm{{gap:12px!important}}.nm svg:first-child{{height:30px;width:30px}}.nm svg+svg{{height:17px}}
.nm.w svg:first-child{{width:46px}}
.ic i{{display:block;background:#000;border-radius:23%;overflow:hidden}}.ic svg{{width:100%;height:100%}}
.use .wh{{background:#fff;--l:#0b1211}}.wh svg{{height:56px;max-width:100%}}
@media(max-width:640px){{body{{padding:36px 20px 64px}}.use{{grid-template-columns:1fr 1fr}}.nm{{grid-column:1/-1}}section{{margin-top:72px}}}}
</style></head><body><header><h1>Your logo, second round</h1><p>Only letters and shapes this time, with one idea in each. Below each logo: next to your name in the menu bar, as an app and tab icon, and on white.</p></header>'''
for n,(k,a,b) in enumerate(T,1):
    v=d[k];ic=''.join(f'<i style="width:{z}px;height:{z}px">{H(v["icon"])}</i>' for z in(64,32,16))
    h+=f'<section><h2><b>{n}</b>{a}</h2><p>{b}</p><div class="big">{L(v["mark"],a+" logo")}</div><div class="use"><div class="nm{" w" if k=="flip" else ""}">{H(v["icon"])}{L(v["name"],"Som Nayak")}</div><div class="ic">{ic}</div><div class="wh">{L(v["mark"],"The logo on white")}</div></div></section>'
open(sys.argv[1],'w',encoding='utf-8').write(h+'</body></html>')
