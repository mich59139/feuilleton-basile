# Icône et images d'aperçu (1200 x 630) affichées par Facebook quand une adresse est partagée
# Usage : python3 sources/apercus.py   (demande les modules fonttools, brotli et playwright)
import os, sys, tempfile
ICI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,ICI); sys.dont_write_bytecode=True
from textes import EPISODES, IMAGES
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from playwright.sync_api import sync_playwright
S=os.path.dirname(ICI)+'/'
f=instancer.instantiateVariableFont(TTFont(S+'polices/bodoni.woff2'),{'wght':600})
gs=f.getGlyphSet(); g=gs[f.getBestCmap()[ord('B')]]
bp=BoundsPen(gs); g.draw(bp); x0,y0,x1,y1=bp.bounds
k=44/(y1-y0); pen=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')); g.draw(TransformPen(pen,(k,0,0,-k,32-k*(x0+x1)/2,32+k*(y0+y1)/2)))
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path fill="#a9c4e8" d="M0 0h64v64H0z"/><path fill="#9d1239" d="{pen.getCommands()}"/></svg>'
open(S+'icone.svg','w').write(svg)

base='''<meta charset=utf-8><base href="file://%s"><link rel=stylesheet href=style.css><style>
html,body{width:1200px;height:630px;overflow:hidden;background:#a9c4e8;color:#171b26}
.cadre{position:relative;width:1200px;height:630px;overflow:hidden}
.cadre>img{position:absolute;inset:0;width:1200px;height:630px;object-fit:cover;max-width:none}
.encre>img{mix-blend-mode:multiply}
.nom{position:absolute;left:0;bottom:0;background:#a9c4e8;padding:26px 44px 30px 44px;font:italic 500 40px/1.05 Bodoni}
.nom b{display:block;font:500 86px/1 Bodoni;margin-top:8px;color:#9d1239}
</style>''' % S
def episode(e):
    img=e['img']; sorte=IMAGES[img][2]
    pos={'mesage':'50% 4%','premol-1835':'50% 40%','sechilienne-1902':'50% 45%','chateau-1835':'50% 45%','briancon-1835':'50% 20%','laffrey':'50% 40%','boilly-1803':'50% 80%'}.get(img,'50% 50%')
    return base+f'<div class="cadre {sorte}"><img src="images/{img}.jpg" style="object-position:{pos}"><div class=nom{" style='bottom:auto;top:0'" if img=="fusees-1827" else ""}>Le feuilleton de Basile<b>{e["rang"]}</b></div></div>'
pages={e['id']:episode(e) for e in EPISODES}
pages['accueil']=base+'''<div class="cadre encre"><img src="images/vizille-1835.jpg" style="object-position:50% 100%"><div class=nom style="padding:30px 48px 36px 48px"><b style="margin:0;font-size:104px;line-height:.96;color:#171b26">Le feuilleton<br>de Basile</b></div></div>'''
pages['sa-vie']=base+'''<div class="cadre" style="display:grid;grid-template-columns:1fr 575px"><div style="padding:0 40px 54px 56px;align-self:end"><div style="font:italic 500 40px/1.05 Bodoni">Le feuilleton de Basile</div><div style="font:500 96px/.98 Bodoni;margin-top:14px">La vie de Basile Bonnardon</div></div><img src="images/portrait.jpg" style="position:static;width:575px;height:630px;object-position:50% 20%"></div>'''
pages['le-livre']=base+'''<div class="cadre" style="background:#1d2c50;color:#fff"><img src="images/couverture.jpg" style="inset:auto;left:64px;top:40px;width:388px;height:550px;box-shadow:0 14px 34px rgb(0 0 0/.4)"><div style="position:absolute;left:512px;right:56px;top:112px"><div style="font:500 92px/1 Bodoni">Les mémoires de Basile Bonnardon</div><div style="font:400 34px/1.35 Literata;margin-top:30px">Médecin vizillois, chirurgien de la Grande Armée, 1786-1863</div></div></div>'''
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':1200,'height':630})
    for n,h in pages.items():
        tmp=os.path.join(tempfile.gettempdir(),'apercu.html'); open(tmp,'w').write('<!doctype html>'+h); pg.goto('file://'+tmp); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(250)
        pg.screenshot(path=S+f'partage/{n}.jpg',type='jpeg',quality=84)
    pg.set_viewport_size({'width':180,'height':180}); pg.set_content(f'<style>body{{margin:0}}svg{{display:block;width:180px;height:180px}}</style>{svg}'); pg.screenshot(path=S+'icone.png')
    b.close()
