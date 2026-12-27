# Vignettes des épisodes pour la page d'accueil : le paysage d'un côté, l'objet et le premier plan de l'autre,
# afin que le titre, écrit dans la page, passe entre les deux.
# Usage : python3 sources/affiches.py   (demande les modules playwright et pillow)
import functools, http.server, io, os, sys, threading
ICI = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(ICI); sys.path.insert(0, ICI); sys.dont_write_bytecode = True
from scenes import S, calques, variables
from PIL import Image
from playwright.sync_api import sync_playwright
L, H, SORTIE = 1080, 1204, 720
class Muet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Muet, directory=SITE)); threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{srv.server_port}/'
CSS = f'''*{{margin:0}}html,body{{background:transparent}}.v{{position:relative;width:{L}px;height:{H}px;overflow:hidden;isolation:isolate}}
.pays{{position:absolute;bottom:0;width:calc(var(--k)*{L}px);aspect-ratio:var(--l)/var(--h);left:calc({L // 2}px - var(--x)*var(--k)*{L}px)}}.pays>*{{position:absolute}}
.ciel,.devant{{inset:0;background:var(--vue) 0 0/100% 100%}}.ciel{{mix-blend-mode:multiply;mask:linear-gradient(transparent,#000 34%)}}
.devant{{background-color:var(--f);background-blend-mode:multiply;mask:var(--masque) 0 0/100% 100%}}.obj{{left:var(--a);top:var(--b);width:var(--c);transform:rotate(var(--r,0deg))}}
.nuit .ciel{{mix-blend-mode:screen;mask:none}}.nuit .devant{{background-blend-mode:screen}}.neige{{inset:-80% 0 0;background:url({base}images/scenes/neige.webp) 0 0/620px,url({base}images/scenes/neige.webp) 210px 130px/980px}}
.fond .v{{background:var(--f)}}.fond .obj,.fond .devant,.fond .neige,.avant .ciel{{display:none}}'''
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome'); g = b.new_page(viewport={'width': L, 'height': H}, device_scale_factor=1)
    for i in [x for x in S if x not in ('accueil', 'vie', 'livre') and (len(sys.argv) < 2 or x in sys.argv[1:])]:
        for sorte in ('fond', 'avant'):
            g.goto(base + 'index.html'); g.set_content(f'<base href="{base}"><style>{CSS}</style><body class="{sorte}"><div class="v" style="{variables(i, base)}">{calques(i, base)}</div>'); g.wait_for_load_state('networkidle')
            im = Image.open(io.BytesIO(g.screenshot(omit_background=True))).convert('RGBA' if sorte == 'avant' else 'RGB').resize((SORTIE, round(SORTIE * H / L)), Image.LANCZOS)
            f = os.path.join(SITE, 'images/affiches', f'{i}-{sorte}.webp'); im.save(f, quality=74 if sorte == 'fond' else 76, method=6); print(f.split('/')[-1], im.size, os.path.getsize(f) // 1024, 'Ko')
    b.close()
