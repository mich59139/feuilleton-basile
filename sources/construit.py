# Construit les pages du feuilleton à partir de textes.py (textes) et de scenes.py (affiches des épisodes).
# Usage : python3 sources/construit.py   (les pages sont écrites dans le dossier parent)
import hashlib, html, json, os, re, sys
ICI = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(ICI)
sys.path.insert(0, ICI); sys.dont_write_bytecode = True
from textes import EPISODES, VIE
from vues import IMAGES, PIECES, RECITS
from scenes import S, OBJETS, calques, variables, lignes
from carte import FONDS, NOMS, PERIODES, VUES, PARCOURS

ADRESSE = 'https://mich59139.github.io/feuilleton-basile/'
ASSO = 'https://www.amisdelhistoiredupaysvizillois.fr/'
FACEBOOK = 'https://www.facebook.com/profile.php?id=61559903292990'
N = '\u00a0'; F = '\u202f'
NOM = f'Basile Bonnardon{N}: le feuilleton'
IMAGES_FB = '2'   # à augmenter quand une image de partage change, car Facebook garde longtemps l'ancienne
LOGO_L, LOGO_H = 560, 267


def typo(t):
    """Espaces insécables, guillemets et apostrophes, sans toucher aux balises."""
    parts = re.split(r'(<[^>]+>)', t)
    for i, p in enumerate(parts):
        if p.startswith('<'): continue
        p = p.replace("'", '’')
        p = re.sub(r'« ', '«' + N, p); p = re.sub(r' »', N + '»', p)
        p = re.sub(r' ([;!?])', F + r'\1', p); p = re.sub(r' :', N + ':', p)
        p = re.sub(r'\b(MM?\.|Mme) ', r'\1' + N, p)
        p = re.sub(r'(\d) (h|€|francs|centimes|pages|ans|candidats|juillet|octobre|novembre|décembre)\b', r'\1' + N + r'\2', p)
        p = re.sub(r'(\d) €', r'\1' + N + '€', p)
        parts[i] = p
    return ''.join(parts)


def brut(t): return html.escape(typo(re.sub(r'<[^>]+>', '', t)), quote=True)


def taille(f):
    """Dimensions d'une image WebP."""
    o = open(os.path.join(SITE, f), 'rb').read(30); n = lambda a, z: int.from_bytes(o[a:z], 'little')
    if o[12:16] == b'VP8X': return n(24, 27) + 1, n(27, 30) + 1
    if o[12:16] == b'VP8L': v = n(21, 25); return (v & 16383) + 1, (v >> 14 & 16383) + 1
    return n(26, 28) & 16383, n(28, 30) & 16383


def vue(v):
    """Une illustration du volet et sa légende."""
    if v['k'] == 'objets':
        n = v['leg'] or v['o'][0][0]; leg, cred = PIECES[n]; dans = ''
        for o, m, *place in v['o']:
            f = f'images/objets/{o}.webp'; w, h = taille(f); assert abs(h / w - OBJETS[o]) < .02, o
            dans += f'<img src="{f}" width="{w}" height="{h}" alt="{brut(leg) if o == v["o"][0][0] else ""}" loading="lazy" data-m="{m} {" ".join(map(str, place))}">'
        cadre = f'<div class="cadre">{dans}</div>'
    else:
        leg, cred = IMAGES[v['n'][0]]; dans = ''
        for i, n in enumerate(v['n']):
            (w, h), (pw, _) = taille(f'images/vues/{n}.webp'), taille(f'images/vues/{n}-p.webp')
            vise = f' data-vise="{" ".join(map(str, (*v["de"], *v["vers"])))}"' if 'de' in v else ''
            dans += f'<img src="images/vues/{n}.webp" srcset="images/vues/{n}-p.webp {pw}w, images/vues/{n}.webp {w}w" sizes="(max-width:900px) {round(44 * w / h)}vh, {round(100 * w / h)}vh" width="{w}" height="{h}" alt="{"" if i else brut(leg)}" loading="lazy"{vise}>'
        if v['k'] == 'lunette': dans = f'<span class="verre">{dans}</span>'
        cadre = f'<button type="button" class="cadre" aria-label="Agrandir : {brut(leg)}">{dans}</button>'
    return f'<figure class="vue" data-k="{v["k"]}">{cadre}<figcaption>{typo(leg)} <span>{typo(cred)}{"" if cred.endswith("</a>") and "livre" in cred else "."}</span></figcaption></figure>'


def scene(i, titre, suite, classe='', attend=False):
    """Affiche plein écran : le titre passe entre le paysage et l'objet. attend : le paysage est chargé à l'approche."""
    st = variables(i); fond = ''
    if attend:
        m = re.search(r';--vue:url\((.*?)\);--masque:url\((.*?)\)', st); st = st.replace(m[0], ''); fond = f' data-fond="{m[1]} {m[2]}"'
    return f'''<section class="{("scene " + classe).strip()}"{fond} style="{st}">
<div class="titre">{titre}</div>
{calques(i, attr=' loading="lazy"' if attend else '')}
<div class="suite">{suite}</div>
</section>'''


def legende(i):
    return f'<p class="bande legende">{typo(S[i]["leg"])} <span>{typo(S[i]["cred"])}.</span></p>'


def objet(i):
    n = S[i]['objets'][-1][0]
    return f'<img class="mini" src="images/objets/{n}.webp" width="200" height="{round(200 * OBJETS[n])}" alt="" loading="lazy">'


PLAN = json.load(open(os.path.join(ICI, 'cartes.json'), encoding='utf-8'))


def etape(lieux, reglages, couleur=None):
    """Une étape, telle que js/carte.js la lit."""
    l = []
    for x in lieux.split():
        bis = x[0] == '~'; k, _, nom = x.lstrip('~').partition('='); assert k in PLAN['lieux'], k   # ~ : nom qui s'efface sur les petits écrans
        l.append([k, typo(nom.replace('_', ' ') or NOMS[k])] + [1] * bis)
    v = dict(l=l); fond = PLAN['lieux'][l[0][0]][0]
    for a, b in reglages.items():
        if a == 'c': b = b.split(); assert all(x in PLAN['lieux'] for x in b), b
        if a in 'rp': assert all(PLAN['routes'][x.lstrip('-')][0] == fond for x in b.split()), b
        if a == 'o': n, k = b.split('@'); assert n in OBJETS and k in PLAN['lieux'], b
        v[a] = b
    assert all(PLAN['lieux'][x[0]][0] == fond for x in l) and all(PLAN['lieux'][x][0] == fond for x in v.get('c', [])), lieux
    if couleur: v.update(f=S[couleur]['fond'], e=S[couleur]['encre'])
    return v


def donnees(v): return json.dumps(v, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


def recit(e):
    """Le texte découpé en passages : à chacun, ce que le volet montre."""
    pas = list(RECITS[e['id']]); blocs = [l.strip() for l in e['texte'].split('\n') if l.strip()]; groupes = []; attente = []
    for b in blocs:
        if pas and b.startswith(pas[0][0]): groupes.append((pas.pop(0)[1], attente + [b])); attente = []
        elif b.startswith('## '): attente.append(b)
        else: groupes[-1][1].extend(attente + [b]); attente = []
    assert not pas and not attente, (e['id'], pas, attente)
    out = ''; ens = []; figures = []
    for i, (v, t) in enumerate(groupes):
        titre = [x for x in t if x.startswith('## ')][:1] if t[0].startswith('## ') else []
        h = corps(dict(texte='\n'.join(t[len(titre):])), i == 0); ou = ''
        if v['k'] == 'carte':
            ens.append(etape(v['lieux'], v['r'], e['id'])); ou = f'<button type="button" class="ou" title="Montrer sur la carte" aria-label="{brut(v["ou"])}, montrer sur la carte">{typo(v["ou"])}</button>\n'
        else: ens.append(len(figures)); figures.append(vue(v))
        bref = ' bref' if len(re.sub(r'<[^>]+>', '', h)) < 125 and i else ''   # une phrase seule est écrite plus grand
        out += f'<section class="pas{bref}">{"<h2>" + typo(titre[0][3:]) + "</h2>" if titre else ""}{ou}{h}</section>\n'
    return out, ens, '\n'.join(figures)


def corps(e, premier=True):
    out = []; liste = []
    def vide():
        if liste: out.append('<ul>' + ''.join(f'<li>{typo(x)}</li>' for x in liste) + '</ul>'); liste.clear()
    for l in e['texte'].split('\n'):
        l = l.strip()
        if not l: continue
        if l.startswith('- '): liste.append(l[2:]); continue
        vide()
        if l.startswith('## '): out.append(f'<h2>{typo(l[3:])}</h2>')
        else:
            sorte = f' class="debut{" accent" if l[0] in "ÀÂÉÈÊÎÔ" else ""}"' if premier else ''; premier = False
            out.append(f'<p{sorte}>{typo(l)}</p>')
    vide(); return '\n'.join(out)


def meta(e): return e['rang'] + (', ' + e['date'] if e['date'] else '')


MARQUE = '<a class="marque" href="{}index.html"><span>Basile Bonnardon\u00a0:</span> <span>le feuilleton</span></a>'


def logo(racine=''):
    return f'<span><img src="{racine}images/logo-lettres.webp" width="{LOGO_L}" height="{LOGO_H}" alt="Les Amis de l’Histoire du Pays Vizillois"></span>'


def onglets_episodes(ici=None, accueil=False):
    """Un onglet par épisode, à sa couleur, rangés par période."""
    def o(i):
        e = PAR[i]; s = S[i]; n = 'P' if i == 'prologue' else i.split('-')[1]
        return f'<a href="{"#affiche-" + n.lower() if accueil else i + ".html"}" data-o="{i}" style="--f:{s["fond"]};--e:{s["encre"]}" title="{brut(e["rang"] + " : " + e["titre"])}" aria-label="{brut(e["rang"] + " : " + e["titre"])}"{" aria-current=" + chr(34) + "true" + chr(34) if i == ici else ""}>{n}</a>'
    g = f'<span><a class="nom" href="{"#affiche-p" if accueil else "prologue.html"}">Prologue</a>{o("prologue")}</span>' + ''.join(f'<span><a class="nom" href="{"" if accueil else "index.html"}#{p["id"]}" data-o="{p["id"]}">{p["court"]}</a>{"".join(o(x) for x in p["episodes"])}</span>' for p in PERIODES)
    return f'<nav class="onglets" aria-label="Épisodes, par période"><div class="bande">{g}</div></nav>'


PAR = {e['id']: e for e in EPISODES}


def empreinte(f): return hashlib.sha256(open(os.path.join(SITE, f), 'rb').read()).hexdigest()[:8]


def page(fichier, titre, description, contenu, onglet='', partage='premiere-page', alt_partage='', sorte='website', titre_partage=None, appel=True, racine='', marque=True, i=None, carte=False, episodes=''):
    adresse = ADRESSE + ('' if fichier == 'index.html' else fichier)
    onglets = ''.join(f'<a href="{racine}{f}"{" aria-current=" + chr(34) + "page" + chr(34) if o == onglet else ""}>{t}</a>'
                      for o, f, t in (('episodes', 'index.html', 'Les épisodes'), ('carte', 'la-carte.html', 'La carte'), ('vie', 'sa-vie.html', 'Sa vie'), ('livre', 'le-livre.html', 'Le livre')))
    tete = '' if fichier == '404.html' else f'''
<meta name="description" content="{brut(description)}">
<link rel="canonical" href="{adresse}">
<meta property="og:site_name" content="{NOM}">
<meta property="og:locale" content="fr_FR">
<meta property="og:type" content="{sorte}">
<meta property="og:url" content="{adresse}">
<meta property="og:title" content="{brut(titre_partage or titre)}">
<meta property="og:description" content="{brut(description)}">
<meta property="og:image" content="{ADRESSE}partage/{partage}.jpg?v={IMAGES_FB}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{brut(alt_partage)}">
<meta name="twitter:card" content="summary_large_image">'''
    couleur = f' style="--f:{S[i]["fond"]};--e:{S[i]["encre"]}"' if i else ''
    avance = f'<link rel="preload" href="images/scenes/{S[i]["pays"]}.jpg" as="image">\n' if i and S[i]['pays'] and carte != 'atlas' else ''
    bandeau = f'''
<aside class="appel"><div class="bande"><img src="{racine}images/objets/livre.webp" width="764" height="1050" alt="" loading="lazy"><p><strong class="gros">Lire toute l’histoire</strong>{typo("<cite>Les mémoires de Basile Bonnardon</cite>, près de 280 pages illustrées, 30 €.")}</p><a class="bouton" href="{racine}le-livre.html">Se procurer le livre</a></div></aside>''' if appel else ''
    doc = f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{brut(titre) + (" | " + NOM if marque else "")}</title>{tete}
<meta name="theme-color" content="#17233f">
<link rel="icon" href="{racine}icone.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{racine}icone.png">
<link rel="preload" href="{racine}polices/bodoni.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{racine}polices/literata.woff2" as="font" type="font/woff2" crossorigin>
{avance}<link rel="stylesheet" href="{racine}style.css">{'<link rel="stylesheet" href="js/leaflet.css"><link rel="stylesheet" href="carte.css">' if carte else ''}{'<link rel="stylesheet" href="deroule.css"><noscript><style>.suivi,.atlas{display:block!important}.suivi .cote{position:static;height:auto}.suivi .vue{position:static;visibility:visible}.suivi .cadre img,.verre{position:static;clip-path:none;max-width:100%;height:auto}.pas{min-height:0}.suivi .carte,.nv,.atlas>.carte{display:none}</style></noscript>' if carte else ''}
</head>
<body{couleur}>
<a class="evitement" href="#contenu">Aller au texte</a>
<header class="barre"><div class="bande"><a class="logo" href="{ASSO}" title="Le site des Amis de l’Histoire du Pays Vizillois">{logo(racine)}</a>{MARQUE.format(racine) if marque else ""}
<nav aria-label="Rubriques">{onglets}</nav></div></header>{episodes}
<main id="contenu">
{contenu}
</main>{bandeau}
<footer><div class="bande"><ul><li><a href="{ASSO}">Le site de l’association</a></li><li><a href="{FACEBOOK}">La page Facebook</a></li><li><a href="{racine}mentions-legales.html">Mentions légales et crédits</a></li></ul></div></footer>{'<script src="js/leaflet.js"></script><script src="js/donnees.js"></script><script src="js/carte.js"></script>' if carte else ''}{'<script src="js/atlas.js"></script>' if carte == 'atlas' else '<script src="js/deroule.js"></script>' if carte else ''}
</body>
</html>
'''
    # l'adresse d'un style ou d'un script change avec son contenu : les visiteurs ne gardent pas une ancienne version en mémoire
    doc = re.sub(r'(href|src)="([^":]*?)((?:js/)?[a-z]+\.(?:css|js))"', lambda m: f'{m[1]}="{m[2]}{m[3]}?v={empreinte(m[3])}"', doc)
    open(os.path.join(SITE, fichier), 'w', encoding='utf-8').write(doc)
    return doc


pages = {}
F_ = lambda e: e['id'] + '.html'

def etape_de(i):
    """L'endroit de la carte complète qui correspond à un épisode : sa première étape dans le parcours de sa période."""
    for p in PERIODES:
        if i in p['episodes']:
            n = [x[0] for x in PARCOURS[p['id']]].index(i); return p['id'] + (f'-{n + 1}' if n else '')
    return 'dauphine'


# ---- Données des cartes : dimensions, morceaux disponibles, lieux et routes
FL = {k: dict(l=v[0], h=v[1], n=v[2], m=v[3], t=f'{typo(FONDS[k]["titre"])}.<span{" class=du" if k == "dauphine" else ""}> {typo(FONDS[k]["sur"])}.</span>') for k, v in PLAN['fonds'].items()}
open(os.path.join(SITE, 'js', 'donnees.js'), 'w', encoding='utf-8').write('/* Écrit par sources/construit.py : ne pas modifier à la main. */\nwindow.CARTES=' + donnees(dict(fonds=FL, lieux=PLAN['lieux'], routes={k: v[1] for k, v in PLAN['routes'].items()}, objets={k: round(v, 4) for k, v in OBJETS.items()})) + ';\n')

# ---- Une page par épisode : l'affiche, le texte et son volet, puis l'affiche du suivant
for i, e in enumerate(EPISODES):
    ap = EPISODES[i + 1] if i + 1 < len(EPISODES) else None; s = S[e['id']]
    lien = ('' if ap else f' Les nouveaux épisodes sont annoncés sur <a href="{FACEBOOK}">la page Facebook</a> de l’association.')
    titre = f'<p class="rang">{typo(meta(e))}</p><h1>{lignes(e["id"])}</h1>'
    texte, ens, figures = recit(e)
    contenu = f'''<article data-id="{e["id"]}" data-page="{F_(e)}" style="--f:{s["fond"]};--e:{s["encre"]}">
{scene(e["id"], titre, f'<p class="chapeau">{typo(e["resume"])}</p>')}
{legende(e["id"])}
<div class="bande"><dl class="fiche"><div><dt>Quand</dt><dd>{typo(e["quand"])}</dd></div><div><dt>Où</dt><dd>{typo(e["ou"])}</dd></div><div><dt>Avec</dt><dd>{typo(e["avec_"])}</dd></div></dl></div>
<div class="suivi">
<div class="texte">
{texte}<p class="suivre"><b>À suivre</b> {typo(e["suite"])}{lien}</p>
</div>
<div class="cote">
<div class="vue carte" role="region" aria-label="Carte du récit"><a class="toute" data-gene href="la-carte.html#{etape_de(e["id"])}">La carte complète</a><p class="source" data-gene></p></div>
{figures}
<div class="nv"><button type="button" aria-label="Illustration précédente">‹</button><span></span><button type="button" aria-label="Illustration suivante">›</button></div>
</div>
<script type="application/json" class="etapes">{donnees(ens)}</script>
</div>
</article>'''
    if ap:
        t = f'<p class="rang">{typo(meta(ap))}</p><h2>{lignes(ap["id"])}</h2>'
        contenu += f'''
<section class="prochain" data-id="{ap["id"]}" data-page="{F_(ap)}">
{scene(ap["id"], t, f'<p class="chapeau">{typo(ap["resume"])}</p><div class="boutons"><a class="bouton" href="{F_(ap)}">Lire la suite</a></div>', attend=True)}
</section>'''
    pages[F_(e)] = page(F_(e), e['titre'], e['resume'], contenu, 'episodes', e['id'], S[e['id']]['leg'], 'article',
                        e['rang'] + ' : ' + e['titre'], i=e['id'], carte=True, episodes=onglets_episodes(e['id']))

# ---- Accueil : le portrait, puis une pile d'affiches, une carte au début de chaque période
der = EPISODES[-1]
assert [x for p in PERIODES for x in p['episodes']] == [e['id'] for e in EPISODES[1:]], 'un épisode manque dans les périodes'


def feuille(ancre, cle, contenu): return f'<div class="cale" id="{ancre}" data-id="{cle}"><div class="feuille">{contenu}</div></div>'


def affiche(e):
    n = 'p' if e['id'] == 'prologue' else e['id'].split('-')[1]
    return feuille(f'affiche-{n}', e['id'], scene(e['id'], f'<p class="rang">{typo(e["rang"])}</p><h2>{lignes(e["id"])}</h2>',
        f'<p class="chapeau">{typo(e["resume"])}</p><div class="boutons"><a class="bouton" href="{F_(e)}">Lire {"le prologue" if n == "p" else "l’épisode " + n}</a></div>', attend=True))


def periode(p):
    v = p['carte']
    return feuille(p['id'], p['id'], f'''<section class="periode"><div class="dit"><p>{p["dates"]}</p><h2>{typo("<br>".join(p["titre"]))}</h2><p>{typo(p["texte"])}</p><a class="bouton" href="la-carte.html#{p["id"]}">Suivre le parcours sur la carte</a></div>
<div class="morceau carte" data-etape="{html.escape(donnees(dict(etape(v["l"], {a: b for a, b in v.items() if a != "l"}), f="#f2a04e", e="#17233f")), quote=True)}"></div></section>''')


empile = affiche(EPISODES[0]) + ''.join('\n' + periode(p) + ''.join('\n' + affiche(PAR[x]) for x in p['episodes']) for p in PERIODES)
empile += f'''
<div class="cale fin"><section class="feuille avenir"><div class="bande"><div><h2>À suivre</h2><p>{typo(der["suite"])}</p><a class="bouton" href="{FACEBOOK}">Être prévenu du prochain épisode sur Facebook</a></div>
<div class="tome"><img src="images/objets/livre.webp" width="764" height="1050" alt="Couverture du livre" loading="lazy"><div><h2>Lire toute l’histoire</h2><p>{typo("<cite>Les mémoires de Basile Bonnardon</cite>, près de 280 pages illustrées, 30 €.")}</p><a class="bouton" href="le-livre.html">Se procurer le livre</a></div></div></div></section></div>'''
accroche = "Né à Vizille en 1786, il fut chirurgien de la Grande Armée, premier adjoint au maire et médecin respecté dans tout le pays vizillois. Voici ses mémoires, épisode par épisode."
boutons = f"""<p class="chapeau">{typo(accroche)}</p>
<div class="boutons"><a class="bouton" href="prologue.html">Commencer par le prologue</a><a class="bouton creux" href="{F_(der)}">Lire le dernier épisode</a></div>"""
accueil = f"""{scene('accueil', f'<h1>{lignes("accueil")}</h1>', boutons, 'accueil')}
{legende('accueil')}
<section class="pile" aria-label="Tous les épisodes, par période">
{empile}
</section>"""
pages['index.html'] = page('index.html', NOM, accroche, accueil, 'episodes', alt_partage='Le portrait de Basile Bonnardon veille sur Vizille.', titre_partage="Les mémoires d'un médecin vizillois, chirurgien de la Grande Armée", marque=False, i='accueil', carte=True, episodes=onglets_episodes(accueil=True), appel=False)

# ---- La carte complète et ses parcours guidés
numero = lambda i: 'P' if i == 'prologue' else i.split('-')[1]
fiches = {e['id']: dict(r=e['rang'], n=numero(e['id']), t=typo(e['titre']), f=S[e['id']]['fond'], e=S[e['id']]['encre'], o=S[e['id']]['objets'][-1][0], u=F_(e)) for e in EPISODES}
parcours = {p['id']: dict(t=typo(' '.join(p['titre'])), d=p['dates'], e=[dict(i=i, q=typo(q), t=typo(t), x=typo(x), v=etape(l, r)) for i, q, t, x, l, r in PARCOURS[p['id']]]) for p in PERIODES}
vues = {k: dict(e=etape(v['l'], {a: b for a, b in v.items() if a != 'l'}), p=[list(x) for x in P]) for k, (v, P) in VUES.items()}
for P in vues.values(): assert all(x[0] in fiches or x[0] in FONDS or x[0] == 'vizille' for x in P['p']) and all(PLAN['lieux'][x[1]][0] == PLAN['lieux'][P['e']['l'][0][0]][0] for x in P['p'])
CHIFFRES = dict(zip(range(8, 17), 'huit neuf dix onze douze treize quatorze quinze seize'.split()))
choix = ''.join(f"""<li><button type="button" data-parcours="{p['id']}"><i>{''.join(f'<i style="background:{S[x]["fond"]}"></i>' for x in p['episodes'])}</i><b>{typo(' '.join(p['titre']))}</b><span>{p['dates']}, {CHIFFRES[len(PARCOURS[p['id']])]} étapes</span></button></li>""" for p in PERIODES)
onglets_cartes = ''.join(f'<button type="button" data-carte="{k}" aria-pressed="false">{FONDS[k]["nom"]}</button>' for k in VUES)
desc_carte = "De Vizille à Varsovie, trois parcours guidés sur des cartes de son époque pour suivre pas à pas la vie de Basile Bonnardon."
pages['la-carte.html'] = page('la-carte.html', 'La carte', desc_carte, f"""<div class="atlas">
<div class="carte" id="atlas" role="region" aria-label="Carte des lieux et des voyages de Basile Bonnardon"><p class="source" data-gene></p></div>
<div class="panneau">
<section class="choix"><h1>La carte</h1><p class="chapeau">{typo("Les lieux et les voyages de Basile Bonnardon sur des cartes de son époque.")}</p>
<h2>Trois parcours guidés</h2><ul class="liste-parcours">{choix}</ul>
<h2>Six cartes à explorer</h2><div class="liste-cartes" role="group" aria-label="Choisir une carte">{onglets_cartes}</div>
<p class="note">{typo("Entre les villes que citent les mémoires, les tracés suivent les grandes routes de l'époque.")}</p></section>
<section class="etape" aria-live="polite" hidden></section>
</div></div>
<script type="application/json" id="donnees-atlas">{donnees(dict(ep=fiches, parcours=parcours, vues=vues))}</script>""", 'carte', 'la-carte', 'La route de Basile Bonnardon, de Vizille à Varsovie, sur une carte de 1811.', titre_partage='La carte des voyages de Basile Bonnardon', appel=False, i='accueil', carte='atlas')

# ---- Sa vie : en couleur, les dates déjà racontées dans le feuilleton
def date(a, txt, l):
    lien = f' <a href="{l}.html">{"Prologue" if l == "prologue" else "Se procurer le livre" if l == "le-livre" else "Épisode " + l.split("-")[1]}</a>' if l else ''
    s = S.get('livre' if l == 'le-livre' else l)
    habit = f' class="grand{" plein" if l == "le-livre" else ""}" style="--f:{s["fond"]};--e:{s["encre"]}"' if s else ' class="grand deuil"' if a == '1863' else ' class="grand"' if a == '1809' else ''
    return f'<li{habit}><b>{a}</b><span>{typo(txt)}{lien}</span>{objet("livre" if l == "le-livre" else l) if l else ""}</li>'
vie = ''.join(date(*v) for v in VIE)
chapeau_vie = "Fils d'un chirurgien de Vizille, apprenti graveur puis étudiant à Paris, il suivit la Grande Armée avant de devenir premier adjoint au maire et médecin respecté dans tout le pays vizillois."
pages['sa-vie.html'] = page('sa-vie.html', 'La vie de Basile Bonnardon', chapeau_vie, f'''{scene('vie', f'<h1>{lignes("vie")}</h1>', f'<p class="chapeau">{typo(chapeau_vie)}</p>', 'portrait')}
{legende('vie')}
<div class="bande recit"><p>{typo("Il tenait un journal, qui a brûlé en 1825 dans l'incendie de Vizille. En 1852, à soixante-six ans, il reprit la plume pour raconter sa vie de mémoire.")}</p>
<p>{typo("Un descendant, Pierre Causse, a recopié ce second manuscrit à la machine avant de le rendre à un lointain cousin. C'est cette copie que les Amis de l'Histoire du Pays Vizillois ont publiée.")}</p></div>
<section class="bande dates"><h2 class="rubrique">En quelques dates</h2><ul class="vie">{vie}</ul></section>''', 'vie', 'sa-vie', 'Portrait de Basile Bonnardon.', appel=False, marque=False, i='vie')

# ---- Le livre
desc_livre = "Un beau livre de près de 280 pages au format A4, imprimé sur papier épais et abondamment illustré. 30 €, à la permanence de l'association ou par la poste."
pages['le-livre.html'] = page('le-livre.html', 'Les mémoires de Basile Bonnardon', desc_livre, f'''{scene('livre', f'<h1>{lignes("livre")}</h1>', '<p class="chapeau">Médecin vizillois, chirurgien de la Grande Armée, 1786-1863</p>', 'ouvrage-scene')}
{legende('livre')}
<div class="bande ouvrage"><p class="prix">30{N}€</p>
<p>{typo("Un beau livre de près de 280 pages au format A4, imprimé sur papier épais et abondamment illustré. Le feuilleton n'en donne qu'un aperçu.")}</p>
<p>{typo("Transcription et explications de Pierre Causse et Robert Aillaud, illustrations de Robert Aillaud. Publié en 2015 par les Amis de l'Histoire du Pays Vizillois.")} <span class="isbn">ISBN{N}978-2-9551929-0-0.</span></p></div>
<div class="moyens"><div class="bande">
<div><h2>À la permanence</h2><p>{typo("325 rue de la République, à Vizille, le lundi de 14 h à 17 h, hors vacances scolaires.")}</p><p>Reprise en janvier{N}2027.</p></div>
<div><h2>Par la poste</h2><p>{typo("Prévoir 15 € de port. Le bon de commande se trouve sur")} <a href="{ASSO}nos-publications/">le site de l’association</a>.</p></div>
<div><h2>Par téléphone ou par courriel</h2><p><a href="tel:+33684550668">06 84 55 06 68</a></p><p><a href="mailto:amis-histoire-vizille@laposte.net">amis-histoire-vizille@laposte.net</a></p></div>
</div></div>''', 'livre', 'le-livre', 'Le livre Les mémoires de Basile Bonnardon dans la plaine de Vizille.', appel=False, marque=False, i='livre')

# ---- Mentions légales et crédits
nom_scene = {e['id']: e['rang'] for e in EPISODES}; nom_scene.update(accueil='Accueil', vie='Sa vie', livre='Le livre')
credits = ''.join(f'<li>{nom_scene[i]}. {typo(s["leg"])} <span>{typo(s["cred"])}.</span></li>' for i, s in S.items())
sauf = {'livre', 'portrait', 'table'}
credits += ''.join(f'<li>{typo(v[0])} <span>{typo(v[1])}.</span></li>' for k, v in list(IMAGES.items()) + list(PIECES.items()) if v and k not in sauf)
credits += ''.join(f'<li>{typo(FONDS[k]["titre"])}. <span>{typo(FONDS[k]["cred"])}.</span></li>' for k in FONDS)
credits += f'<li>Couverture du livre. <span>{typo("Les Amis de l’Histoire du Pays Vizillois, 2015.")}</span></li>'
pages['mentions-legales.html'] = page('mentions-legales.html', 'Mentions légales et crédits', "Éditeur, hébergeur, données personnelles, sources des textes et origine des images du feuilleton consacré à Basile Bonnardon.", f'''<div class="bande mentions"><h1>Mentions légales et crédits</h1>
<div class="blocs">
<section><h2>Éditeur</h2><p>Les Amis de l’Histoire du Pays Vizillois, association régie par la loi du 1<sup>er</sup>{N}juillet 1901.</p><p>Directeur de la publication{N}: Michel Thuillier</p><p>325 rue de la République, 38220{N}Vizille</p><p><a href="tel:+33684550668">06 84 55 06 68</a></p><p><a href="mailto:amis-histoire-vizille@laposte.net">amis-histoire-vizille@laposte.net</a></p></section>
<section><h2>Hébergeur</h2><p>GitHub, Inc.</p><p>88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis</p><p><a href="tel:+18774484820">+1 877 448 4820</a></p></section>
<section><h2>Données personnelles</h2><p>{typo("Ce site ne dépose aucun cookie, ne mesure pas sa fréquentation et ne contient aucun formulaire. Pour des raisons de sécurité, l'hébergeur enregistre l'adresse IP des visiteurs.")}</p></section>
<section><h2>Textes</h2><p>{typo("Les épisodes sont rédigés d'après <cite>Les mémoires de Basile Bonnardon</cite>, publiés en 2015 par l'association. La transcription et les explications sont de Pierre Causse et Robert Aillaud.")}</p></section>
</div>
<h2 class="rubrique">Crédits des images</h2><ul class="credits">{credits}</ul></div>''', '', alt_partage=S['accueil']['leg'])

# ---- Page introuvable
page('404.html', 'Page introuvable', '', f'''<div class="bande mentions"><h1>Cette page n’existe pas</h1><p class="chapeau">L’adresse est peut-être incomplète ou la page a changé de nom.</p><p><a class="bouton" href="{ADRESSE}">Voir tous les épisodes</a></p></div>''', racine=ADRESSE)

# ---- Contrôles de rédaction
print(len(pages), 'pages')
for nom, doc in pages.items():
    txt = re.sub(r'<style.*?</style>|<script.*?</script>', '', doc, flags=re.S); txt = html.unescape(re.sub(r'<[^>]+>', ' ', txt))
    metas = ' '.join(html.unescape(x) for x in re.findall(r'content="([^"]*)"', doc))
    txt += ' '.join(re.sub(r'<[^>]+>', ' ', x) for x in re.findall(r'"(?:q|t|x)":"((?:[^"\\\\]|\\\\.)*)"', ' '.join(re.findall(r'<script type="application/json"[^>]*>(.*?)</script>', doc, flags=re.S))))
    for motif, quoi in ((r', et\b', 'virgule devant et'), ('—', 'tiret long'), (r'\b[Oo]n\b', 'pronom on'), (r'\bgenre\b', 'genre'), (r"'", 'apostrophe droite'), (r'\{|\}', 'accolade')):
        for source in (txt, metas):
            for m in re.finditer(motif, source): print(nom, '|', quoi, ':', source[max(0, m.start() - 50):m.end() + 30].replace('\n', ' '))
