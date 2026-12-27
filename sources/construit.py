# Construit les pages du feuilleton à partir de textes.py (textes) et de scenes.py (affiches des épisodes).
# Usage : python3 sources/construit.py   (les pages sont écrites dans le dossier parent)
import html, os, re, sys
ICI = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(ICI)
sys.path.insert(0, ICI); sys.dont_write_bytecode = True
from textes import EPISODES, IMAGES, VIE
from scenes import S, OBJETS, calques, variables, lignes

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


def image(nom, w, h, alt='', paresse=True, sizes='(max-width:860px) 92vw, 58vw'):
    petit = f'images/petit/{nom}.jpg'
    jeu = f' srcset="{petit} 640w, images/{nom}.jpg {w}w" sizes="{sizes}"' if w > 700 else ''
    return (f'<img src="images/{nom}.jpg"{jeu} width="{w}" height="{h}" alt="{alt}"' + (' loading="lazy"' if paresse else '') + '>')


def fig(nom):
    leg, cred, sorte, w, h = IMAGES[nom]
    return (f'<figure class="{sorte}">{image(nom, w, h, brut(leg))}'
            f'<figcaption>{typo(leg)} <span>{typo(cred)}.</span></figcaption></figure>').replace(' class=""', '')


def vignette(e):
    """Petite affiche : le titre, écrit dans la page, passe entre le paysage et l'objet."""
    i = e['id']; s = S[i]
    img = lambda q: f'<img class="{q}" src="images/affiches/{i}-{q}.webp" width="720" height="803" alt="" loading="lazy">'
    return (f'<span class="petite" style="--f:{s["fond"]};--e:{s["encre"]};--corps:{s["corps"]}">{img("fond")}'
            f'<small>{e["rang"]}</small><strong>{lignes(i)}</strong>{img("avant")}</span>')


def scene(i, titre, suite, classe=''):
    """Affiche en tête de page : le titre passe entre le paysage et l'objet."""
    return f'''<section class="{("scene " + classe).strip()}" style="{variables(i)}">
<div class="titre">{titre}</div>
{calques(i)}
<div class="suite">{suite}</div>
</section>'''


def legende(i):
    return f'<p class="bande legende">{typo(S[i]["leg"])} <span>{typo(S[i]["cred"])}.</span></p>'


def objet(i):
    n = S[i]['objets'][-1][0]
    return f'<img class="mini" src="images/objets/{n}.webp" width="200" height="{round(200 * OBJETS[n])}" alt="" loading="lazy">'


def corps(e):
    out = []; liste = []; premier = True
    def vide():
        if liste: out.append('<ul>' + ''.join(f'<li>{typo(x)}</li>' for x in liste) + '</ul>'); liste.clear()
    for l in e['texte'].split('\n'):
        l = l.strip()
        if not l: continue
        if l.startswith('- '): liste.append(l[2:]); continue
        vide()
        if l.startswith('## '): out.append(f'<h2>{typo(l[3:])}</h2>')
        elif l.startswith('[['): out.append(fig(l[2:-2]))
        else:
            sorte = f' class="debut{" accent" if l[0] in "ÀÂÉÈÊÎÔ" else ""}"' if premier else ''; premier = False
            out.append(f'<p{sorte}>{typo(l)}</p>')
    vide(); return '\n'.join(out)


def meta(e): return e['rang'] + (', ' + e['date'] if e['date'] else '')


MARQUE = '<a class="marque" href="{}index.html"><span>Basile Bonnardon\u00a0:</span> <span>le feuilleton</span></a>'


def logo(racine=''):
    return f'<span><img src="{racine}images/logo-lettres.webp" width="{LOGO_L}" height="{LOGO_H}" alt="Les Amis de l’Histoire du Pays Vizillois"></span>'


def page(fichier, titre, description, contenu, onglet='', partage='premiere-page', alt_partage='', sorte='website', titre_partage=None, appel=True, racine='', marque=True, i=None):
    adresse = ADRESSE + ('' if fichier == 'index.html' else fichier)
    onglets = ''.join(f'<a href="{racine}{f}"{" aria-current=" + chr(34) + "page" + chr(34) if o == onglet else ""}>{t}</a>'
                      for o, f, t in (('episodes', 'index.html', 'Les épisodes'), ('vie', 'sa-vie.html', 'Sa vie'), ('livre', 'le-livre.html', 'Le livre')))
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
    avance = f'<link rel="preload" href="images/scenes/{S[i]["pays"]}.jpg" as="image">\n' if i and S[i]['pays'] else ''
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
{avance}<link rel="stylesheet" href="{racine}style.css">
</head>
<body{couleur}>
<a class="evitement" href="#contenu">Aller au texte</a>
<header class="barre"><div class="bande"><a class="logo" href="{ASSO}" title="Le site des Amis de l’Histoire du Pays Vizillois">{logo(racine)}</a>{MARQUE.format(racine) if marque else ""}
<nav aria-label="Rubriques">{onglets}</nav></div></header>
<main id="contenu">
{contenu}
</main>{bandeau}
<footer><div class="bande"><ul><li><a href="{ASSO}">Le site de l’association</a></li><li><a href="{FACEBOOK}">La page Facebook</a></li><li><a href="{racine}mentions-legales.html">Mentions légales et crédits</a></li></ul></div></footer>
</body>
</html>
'''
    open(os.path.join(SITE, fichier), 'w', encoding='utf-8').write(doc)
    return doc


pages = {}
F_ = lambda e: e['id'] + '.html'

# ---- Une page par épisode
for i, e in enumerate(EPISODES):
    av = EPISODES[i - 1] if i else None; ap = EPISODES[i + 1] if i + 1 < len(EPISODES) else None
    def voisin(v, rel):
        s = S[v['id']]
        return f'<a href="{F_(v)}" rel="{rel}" style="--f:{s["fond"]};--e:{s["encre"]}">{objet(v["id"])}<span><small>{v["rang"]}</small>{typo(v["titre"])}</span></a>'
    a = S['accueil']; retour = f'<a href="index.html" style="--f:{a["fond"]};--e:{a["encre"]}">{objet("accueil")}<span>Tous les épisodes</span></a>'
    nav = '<nav class="voisins" aria-label="Autres épisodes">' + (voisin(av, 'prev') if av else retour) + (voisin(ap, 'next') if ap else retour) + '</nav>'
    lien = ('' if ap else f' Les nouveaux épisodes sont annoncés sur <a href="{FACEBOOK}">la page Facebook</a> de l’association.')
    titre = f'<p class="rang">{typo(meta(e))}</p><h1>{lignes(e["id"])}</h1>'
    contenu = f'''<article>
{scene(e["id"], titre, f'<p class="chapeau">{typo(e["resume"])}</p>')}
{legende(e["id"])}
<div class="bande"><dl class="fiche"><div><dt>Quand</dt><dd>{typo(e["quand"])}</dd></div><div><dt>Où</dt><dd>{typo(e["ou"])}</dd></div><div><dt>Avec</dt><dd>{typo(e["avec_"])}</dd></div></dl></div>
<div class="bande colonnes">
{corps(e)}
<p class="suivre"><b>À suivre</b> {typo(e["suite"])}{lien}</p>
</div>
{nav}
</article>'''
    pages[F_(e)] = page(F_(e), e['titre'], e['resume'], contenu, 'episodes', e['id'], S[e['id']]['leg'], 'article',
                        e['rang'] + ' : ' + e['titre'], i=e['id'])

# ---- Accueil
ordre = ['Vizille', 'Vaulnaveys', 'Notre-Dame-de-Mésage', 'Laffrey', 'Séchilienne', 'Eybens', 'Grenoble', 'Paris', 'Boulogne-sur-Mer', 'Varsovie']
assert set(ordre) == {l for e in EPISODES for l in e['lieux']}
der = EPISODES[-1]
cartes = ''.join(f'''
<li data-lieux="{'|'.join(e['lieux'])}"><a href="{F_(e)}">{vignette(e)}<span class="resume">{typo(e['resume'])}</span></a></li>''' for e in EPISODES)
cartes += f'''
<li class="avenir" data-lieux=""><strong class="gros">À suivre</strong><span>{typo(der["suite"])}</span><a href="{FACEBOOK}">Suivre la page Facebook</a></li>
'''
lieux = ''.join(f'<button type="button" aria-pressed="false">{l}</button>' for l in ordre)
accroche = "Né à Vizille en 1786, il fut chirurgien de la Grande Armée, premier adjoint au maire et médecin respecté dans tout le pays vizillois. Voici ses mémoires, épisode par épisode."
boutons = f'''<p class="chapeau">{typo(accroche)}</p>
<div class="boutons"><a class="bouton" href="prologue.html">Commencer par le prologue</a><a class="bouton creux" href="{F_(der)}">Lire le dernier épisode</a></div>'''
accueil = f'''{scene('accueil', f'<h1>{lignes("accueil")}</h1>', boutons, 'accueil')}
{legende('accueil')}
<section class="bande liste"><div class="chef"><h2 class="rubrique">Tous les épisodes</h2><div class="lieux" role="group" aria-label="Trier par lieu"><button type="button" id="tous" aria-pressed="true">Tous les lieux</button>{lieux}</div></div>
<ul class="cartes" id="cartes">{cartes}</ul></section>
<script>
{{
const boutons=[...document.querySelectorAll('.lieux button')],cartes=[...document.querySelectorAll('#cartes li')];
for(const b of boutons)b.addEventListener('click',()=>{{
  for(const x of boutons)x.setAttribute('aria-pressed',x===b);
  for(const c of cartes)c.hidden=b.id!=='tous'&&!c.dataset.lieux.split('|').includes(b.textContent);
}});
}}
</script>'''
pages['index.html'] = page('index.html', NOM, accroche, accueil, 'episodes', alt_partage='Le portrait de Basile Bonnardon veille sur Vizille.', titre_partage="Les mémoires d'un médecin vizillois, chirurgien de la Grande Armée", marque=False, i='accueil')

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
credits += ''.join(f'<li>{typo(v[0])} <span>{typo(v[1])}.</span></li>' for v in IMAGES.values())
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
    for motif, quoi in ((r', et\b', 'virgule devant et'), ('—', 'tiret long'), (r'\b[Oo]n\b', 'pronom on'), (r'\bgenre\b', 'genre'), (r"'", 'apostrophe droite'), (r'\{|\}', 'accolade')):
        for source in (txt, metas):
            for m in re.finditer(motif, source): print(nom, '|', quoi, ':', source[max(0, m.start() - 50):m.end() + 30].replace('\n', ' '))
