# Icône et images d'aperçu (1200 x 630) affichées par Facebook quand une adresse est partagée
# Usage : python3 sources/apercus.py [épisode]   (demande les modules fonttools, brotli et playwright)
import functools, http.server, os, sys, threading
ICI = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(ICI); sys.path.insert(0, ICI); sys.dont_write_bytecode = True
from scenes import S, calques, variables
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from playwright.sync_api import sync_playwright

f = instancer.instantiateVariableFont(TTFont(SITE + '/polices/bodoni.woff2'), {'wght': 700})
gs = f.getGlyphSet(); g = gs[f.getBestCmap()[ord('B')]]
bp = BoundsPen(gs); g.draw(bp); x0, y0, x1, y1 = bp.bounds
k = 44 / (y1 - y0); pen = SVGPathPen(gs, ntos=lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')); g.draw(TransformPen(pen, (k, 0, 0, -k, 32 - k * (x0 + x1) / 2, 32 + k * (y0 + y1) / 2)))
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path fill="{S["accueil"]["fond"]}" d="M0 0h64v64H0z"/><path fill="#17233f" d="{pen.getCommands()}"/></svg>'
open(SITE + '/icone.svg', 'w').write(svg)


class Muet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Muet, directory=SITE)); threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{srv.server_port}/'

# Facebook écrit le titre de la page sous l'image : l'image ne le répète pas.
# Quand une image change, augmenter IMAGES_FB dans construit.py, car Facebook garde longtemps l'ancienne.
SERIE = (['Basile', 'Bonnardon\u00a0:', 'le feuilleton'], 5.57)
TEXTES = {'vie': (['De la Révolution', 'au Second', 'Empire'], 7.1), 'livre': (['Près de', '280 pages,', '30 €'], 4.7)}
CSS = '''html,body{width:1200px;height:630px;overflow:hidden}
.scene{height:534px;min-height:0;--w:min(var(--v),534px/var(--p));--bord:44px;--taille:min(118px,(1200px - 44px - var(--w)*(1 - var(--o)))/var(--em));padding-inline:44px}
.titre{padding-top:30px}.accueil .titre{padding-top:92px}
.pied{position:absolute;z-index:6;left:0;right:0;bottom:0;height:96px;background:#17233f}
.pied .l{position:absolute;left:44px;top:10px;height:76px;width:auto;max-width:none}
.pied .v{position:absolute;right:40px;bottom:12px;height:158px;width:auto;max-width:none;filter:drop-shadow(0 8px 12px #0008)}'''
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome'); pg = b.new_page(viewport={'width': 1200, 'height': 630}, reduced_motion='reduce')
    for i in [x for x in S if len(sys.argv) < 2 or x in sys.argv[1:]]:
        nom = {'accueil': 'premiere-page', 'vie': 'sa-vie', 'livre': 'le-livre'}.get(i, i); texte, em = TEXTES.get(i, SERIE)
        livre = '' if i == 'livre' else '<img class="v" src="images/objets/livre.webp">'
        pg.goto(base + 'index.html')
        pg.set_content(f'<!doctype html><base href="{base}"><link rel="stylesheet" href="style.css"><style>{CSS}</style><section class="scene {"portrait" if i == "vie" else i}" style="{variables(i, base)};--em:{em};--o:{S[i]["large"][0] - .02 if i in TEXTES else min(S[i]["large"][0] - .02, .1)};{"--em:5.57" if i not in TEXTES else ""}">'
                       f'<div class="titre"><h1>{"".join("<span>" + l + "</span>" for l in texte)}</h1></div>{calques(i)}</section><div class="pied"><img class="l" src="images/logo-lettres.webp">{livre}</div>')
        pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(150)
        pg.screenshot(path=f'{SITE}/partage/{nom}.jpg', type='jpeg', quality=85)
    pg.set_viewport_size({'width': 180, 'height': 180}); pg.set_content(f'<style>body{{margin:0}}svg{{display:block;width:180px;height:180px}}</style>{svg}'); pg.screenshot(path=SITE + '/icone.png')
    b.close()
