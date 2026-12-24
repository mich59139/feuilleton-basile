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
.cadre{position:relative;width:1200px;height:492px;overflow:hidden;background:#a9c4e8}
.cadre>img{position:absolute;inset:0;width:1200px;height:492px;object-fit:cover;max-width:none}
.encre>img{mix-blend-mode:multiply}
.pied{position:absolute;left:0;right:0;bottom:0;height:138px;background:#1d2c50;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 44px}
.pied p{margin:0;font:italic 500 34px/1.1 Bodoni}.pied p,.pied b{white-space:nowrap}.pied b{display:block;font:500 56px/1 Bodoni;margin-top:8px}
.pied img{width:240px;height:auto;flex:none;max-width:none}
</style>''' % S
PIED=lambda haut,bas: f'<div class=pied><p>{haut}<b>{bas}</b></p><img src="images/logo.webp"></div>'
# Facebook écrit le titre de la page sous l'image : l'image ne le répète pas
def episode(e):
    img=e['img']; sorte=IMAGES[img][2]
    pos={'mesage':'50% 4%','premol-1835':'50% 45%','sechilienne-1902':'50% 16%','briancon-1835':'50% 20%','laffrey':'50% 45%','boilly-1803':'50% 85%','chateau-duchemin':'50% 30%','fusees-1827':'50% 100%'}.get(img,'50% 60%')
    return base+f'<div class="cadre {sorte}"><img src="images/{img}.jpg" style="object-position:{pos}"></div>'+PIED('Le feuilleton de','Basile Bonnardon')
pages={e['id']:episode(e) for e in EPISODES}
pages['accueil']=base+'<div class="cadre encre"><img src="images/vizille-1835.jpg" style="object-position:50% 34%"></div>'+PIED('Vizille, 1786-1863','Chirurgien de la Grande Armée')
pages['sa-vie']=base+'''<div class="cadre" style="display:grid;grid-template-columns:1fr 560px"><div style="padding:0 20px 0 44px;align-self:center;white-space:nowrap;font:500 47px/1.5 Bodoni">Apprenti graveur<br>Étudiant à Paris<br>Chirurgien militaire<br>Médecin à Vizille<br>Premier adjoint au maire</div><img src="images/portrait.jpg" style="position:static;width:560px;height:492px;object-position:50% 12%"></div>'''+PIED('De la Révolution','au Second Empire')
pages['le-livre']=base+'''<div class="cadre"><img src="images/couverture.jpg" style="inset:auto;left:44px;top:30px;width:326px;height:462px;object-position:50% 0"><div style="position:absolute;left:430px;right:44px;top:96px;font:500 64px/1.28 Bodoni">Près de 280 pages<br>au format A4,<br>abondamment illustrées</div></div>'''+PIED('À la permanence ou par la poste','30 €')
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':1200,'height':630})
    for n,h in pages.items():
        tmp=os.path.join(tempfile.gettempdir(),'apercu.html'); open(tmp,'w').write('<!doctype html>'+h); pg.goto('file://'+tmp); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(250)
        pg.screenshot(path=S+f'partage/{n}.jpg',type='jpeg',quality=84)
    pg.set_viewport_size({'width':180,'height':180}); pg.set_content(f'<style>body{{margin:0}}svg{{display:block;width:180px;height:180px}}</style>{svg}'); pg.screenshot(path=S+'icone.png')
    b.close()
