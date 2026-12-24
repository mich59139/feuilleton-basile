# Construit les pages du feuilleton à partir de textes.py.
# Usage : python3 sources/construit.py   (les pages sont écrites dans le dossier parent)
import html, os, re, sys
ICI = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(ICI)
sys.path.insert(0, ICI); sys.dont_write_bytecode = True
from textes import EPISODES, IMAGES, VIE

ADRESSE = 'https://mich59139.github.io/feuilleton-basile/'
ASSO = 'https://www.amisdelhistoiredupaysvizillois.fr/'
FACEBOOK = 'https://www.facebook.com/profile.php?id=61559903292990'
NOM = 'Le feuilleton de Basile Bonnardon'
N = '\u00a0'; F = '\u202f'
LOGO_L, LOGO_H = 560, 267


def typo(t):
    """Espaces insécables, guillemets et apostrophes, sans toucher aux balises."""
    parts = re.split(r'(<[^>]+>)', t)
    for i, p in enumerate(parts):
        if p.startswith('<'): continue
        p = p.replace("'", '’')
        p = re.sub(r'« ', '«' + N, p); p = re.sub(r' »', N + '»', p)
        p = re.sub(r' ([;!?])', F + r'\1', p); p = re.sub(r' :', N + ':', p)
        p = re.sub(r'\b(MM?\.) ', r'\1' + N, p)
        p = re.sub(r'(\d) (h|€|francs|centimes|pages|ans|candidats|juillet|octobre|novembre|décembre)\b', r'\1' + N + r'\2', p)
        p = re.sub(r'(\d) €', r'\1' + N + '€', p)
        parts[i] = p
    return ''.join(parts)


def brut(t): return html.escape(typo(re.sub(r'<[^>]+>', '', t)), quote=True)


def image(nom, w, h, alt='', paresse=True, sizes='(max-width:860px) 92vw, 58vw'):
    petit = f'images/petit/{nom}.jpg'
    jeu = f' srcset="{petit} 640w, images/{nom}.jpg {w}w" sizes="{sizes}"' if w > 700 else ''
    return (f'<img src="images/{nom}.jpg"{jeu} width="{w}" height="{h}" alt="{alt}"' + (' loading="lazy"' if paresse else '') + '>')


def fig(nom, paresse=True):
    leg, cred, sorte, w, h = IMAGES[nom]
    return (f'<figure class="{sorte}">{image(nom, w, h, brut(leg), paresse)}'
            f'<figcaption>{typo(leg)} <span>{typo(cred)}.</span></figcaption></figure>').replace(' class=""', '')


def vignette(nom, paresse=True, sizes='(max-width:700px) 92vw, 400px'):
    leg, cred, sorte, w, h = IMAGES[nom]
    return f'<span class="{("vue " + sorte).strip()}">{image(nom, w, h, "", paresse, sizes)}</span>'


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
        elif l == '[[img]]': out.append(fig(e['img2']))
        else:
            out.append(f'<p{" class=" + chr(34) + "debut" + chr(34) if premier else ""}>{typo(l)}</p>'); premier = False
    vide(); return '\n'.join(out)


def meta(e): return e['rang'] + (', ' + e['date'] if e['date'] else '')


MARQUE = '<a class="marque" href="{}index.html">Le feuilleton de <span>Basile Bonnardon</span></a>'


def logo(racine=''):
    return f'<span><img src="{racine}images/logo.webp" width="{LOGO_L}" height="{LOGO_H}" alt="Les Amis de l’Histoire du Pays Vizillois"></span>'


def page(fichier, titre, description, contenu, onglet='', partage='accueil', alt_partage='', sorte='website', titre_partage=None, appel=True, racine='', marque=True):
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
<meta property="og:image" content="{ADRESSE}partage/{partage}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{brut(alt_partage)}">
<meta name="twitter:card" content="summary_large_image">'''
    bandeau = f'''
<aside class="appel"><div class="bande"><img src="{racine}images/couverture.jpg" width="705" height="1000" alt="" loading="lazy"><p><strong>Lire toute l’histoire</strong>{typo("<cite>Les mémoires de Basile Bonnardon</cite>, près de 280 pages illustrées, 30 €.")}</p><a class="bouton" href="{racine}le-livre.html">Se procurer le livre</a></div></aside>''' if appel else ''
    doc = f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{brut(titre) + (" | " + NOM if marque else "")}</title>{tete}
<meta name="theme-color" content="#1d2c50">
<link rel="icon" href="{racine}icone.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{racine}icone.png">
<link rel="preload" href="{racine}polices/bodoni.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{racine}polices/literata.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{racine}style.css">
</head>
<body>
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
    retour = '<a href="index.html"><small>Retour</small>Tous les épisodes</a>'
    nav = '<nav class="voisins" aria-label="Autres épisodes">'
    nav += f'<a href="{F_(av)}" rel="prev"><small>{av["rang"]}</small>{typo(av["titre"])}</a>' if av else retour
    nav += f'<a href="{F_(ap)}" rel="next"><small>{ap["rang"]}</small>{typo(ap["titre"])}</a>' if ap else retour
    nav += '</nav>'
    lien = ('' if ap else f' Les nouveaux épisodes sont annoncés sur <a href="{FACEBOOK}">la page Facebook</a> de l’association.')
    contenu = f'''<article>
<div class="bande tete"><div class="intro"><p class="rang">{typo(meta(e))}</p><h1>{typo(e["titre"])}</h1><p class="chapeau">{typo(e["resume"])}</p>
<dl><div><dt>Quand</dt><dd>{typo(e["quand"])}</dd></div><div><dt>Où</dt><dd>{typo(e["ou"])}</dd></div><div><dt>Avec</dt><dd>{typo(e["avec_"])}</dd></div></dl></div>
{fig(e["img"], paresse=False)}</div>
<div class="bande colonnes">
{corps(e)}
<p class="suivre"><b>À suivre.</b> {typo(e["suite"])}{lien}</p>
</div>
{nav}
</article>'''
    pages[F_(e)] = page(F_(e), e['titre'], e['resume'], contenu, 'episodes', e['id'], IMAGES[e['img']][0], 'article',
                        (e['rang'] + ' : ' if e['rang'] != 'Prologue' else 'Prologue : ') + e['titre'])

# ---- Accueil
ordre = ['Vizille', 'Vaulnaveys', 'Notre-Dame-de-Mésage', 'Laffrey', 'Séchilienne', 'Eybens', 'Grenoble', 'Paris', 'Boulogne-sur-Mer']
assert set(ordre) == {l for e in EPISODES for l in e['lieux']}
der = EPISODES[-1]
cartes = ''.join(f'''
<li data-lieux="{'|'.join(e['lieux'])}"><a href="{F_(e)}">{vignette(e['img'])}<small>{e['rang']}</small><strong>{typo(e['titre'])}</strong><span>{typo(e['resume'])}</span></a></li>''' for e in EPISODES)
cartes += f'''
<li class="avenir" data-lieux=""><strong>À suivre</strong><span>{typo(der["suite"])}</span><a href="{FACEBOOK}">Suivre la page Facebook</a></li>
'''
lieux = ''.join(f'<button type="button" aria-pressed="false">{l}</button>' for l in ordre)
accroche = "Né à Vizille en 1786, il fut chirurgien de la Grande Armée, premier adjoint au maire et médecin respecté dans tout le pays vizillois. Voici ses mémoires, épisode par épisode."
accueil = f'''<section class="affiche">
<div class="bande"><h1><span>Le feuilleton de</span> <span>Basile Bonnardon</span></h1>
<div><p>{typo(accroche)}</p>
<div class="boutons"><a class="bouton" href="prologue.html">Commencer par le prologue</a><a class="bouton creux" href="{F_(der)}">Lire le dernier épisode</a></div></div></div>
<img src="images/vizille-1835.jpg" srcset="images/petit/vizille-1835.jpg 1000w, images/vizille-1835.jpg 2000w" sizes="100vw" width="2000" height="1369" alt="Vizille vers 1835 : le château domine les maisons du bourg, des habitants marchent sur la route pavée.">
<p class="bande legende">{typo("Vizille vers 1835, du vivant de Basile. Lithographie d'Alexandre Debelle, <cite>Album du Dauphiné</cite>.")}</p>
</section>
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
pages['index.html'] = page('index.html', NOM, accroche, accueil, 'episodes', 'accueil', "Vizille vers 1835, lithographie d'Alexandre Debelle.", marque=False)

# ---- Sa vie
vie = ''.join(f'<li><b>{a}</b><span>{typo(t)}' + (f' <a href="{l}.html">{"Prologue" if l == "prologue" else "Épisode " + l.split("-")[1]}</a>' if l else '') + '</span></li>' for a, t, l in VIE)
chapeau_vie = "Fils d'un chirurgien de Vizille, apprenti graveur puis étudiant à Paris, il suivit la Grande Armée avant de devenir premier adjoint au maire et médecin respecté dans tout le pays vizillois. Il a vécu de la Révolution au Second Empire."
pages['sa-vie.html'] = page('sa-vie.html', 'La vie de Basile Bonnardon', chapeau_vie, f'''<div class="bande tete"><div class="intro"><h1>La vie de Basile Bonnardon</h1>
<p class="chapeau">{typo(chapeau_vie)}</p>
<p>{typo("Il tenait un journal, qui a brûlé en 1825 dans l'incendie de Vizille. En 1852, à soixante-six ans, il reprit la plume pour raconter sa vie de mémoire. Un descendant, Pierre Causse, a recopié ce second manuscrit à la machine avant de le rendre à un lointain cousin. C'est cette copie que les Amis de l'Histoire du Pays Vizillois ont publiée.")}</p></div>
<figure class="portrait">{image("portrait", 960, 1054, "Portrait peint de Basile Bonnardon âgé, crâne dégarni, favoris blancs, cravate blanche et manteau brun.", False)}<figcaption><span>{typo("Interprétation de Michel Thuillier, d'après le tableau de famille reproduit sur la couverture du livre.")}</span></figcaption></figure></div>
<section class="bande dates"><h2 class="rubrique">En quelques dates</h2><ul class="vie">{vie}</ul></section>''', 'vie', 'sa-vie', 'Portrait de Basile Bonnardon.', marque=False)

# ---- Le livre
desc_livre = "Un beau livre de près de 280 pages au format A4, imprimé sur papier épais et abondamment illustré. 30 €, à la permanence de l'association ou par la poste."
pages['le-livre.html'] = page('le-livre.html', 'Les mémoires de Basile Bonnardon', desc_livre, f'''<div class="bande ouvrage"><img src="images/couverture.jpg" width="705" height="1000" alt="Couverture du livre : le portrait de Basile Bonnardon au-dessus du château de Vizille.">
<div><h1>Les mémoires de Basile Bonnardon</h1><p class="chapeau">Médecin vizillois, chirurgien de la Grande Armée, 1786-1863</p>
<p class="prix">30{N}€</p>
<p>{typo("Un beau livre de près de 280 pages au format A4, imprimé sur papier épais et abondamment illustré. Le feuilleton n'en donne qu'un aperçu.")}</p>
<p>{typo("Transcription et explications de Pierre Causse et Robert Aillaud, illustrations de Robert Aillaud. Publié en 2015 par les Amis de l'Histoire du Pays Vizillois.")} ISBN{N}978-2-9551929-0-0.</p></div></div>
<div class="moyens"><div class="bande">
<div><h2>À la permanence</h2><p>{typo("325 rue de la République, à Vizille, le lundi de 14 h à 17 h, hors vacances scolaires.")}</p><p>Reprise en janvier{N}2027.</p></div>
<div><h2>Par la poste</h2><p>{typo("Prévoir 15 € de port. Le bon de commande se trouve sur")} <a href="{ASSO}nos-publications/">le site de l’association</a>.</p></div>
<div><h2>Par téléphone ou par courriel</h2><p><a href="tel:+33684550668">06 84 55 06 68</a></p><p><a href="mailto:amis-histoire-vizille@laposte.net">amis-histoire-vizille@laposte.net</a></p></div>
</div></div>''', 'livre', 'le-livre', 'Couverture du livre Les mémoires de Basile Bonnardon.', appel=False, marque=False)

# ---- Mentions légales et crédits
credits = ''.join(f'<li>{typo(v[0])} <span>{typo(v[1])}.</span></li>' for v in IMAGES.values())
credits = f'<li>{typo("Vizille vers 1835 (bandeau d&#39;accueil).").replace("&#39;", "’")} <span>{typo("Lithographie d’Alexandre Debelle, <cite>Album du Dauphiné</cite>")}.</span></li>' + credits
credits += f'<li>Portrait de Basile Bonnardon. <span>{typo("Interprétation de Michel Thuillier, d’après le tableau de famille reproduit sur la couverture du livre.")}</span></li>'
credits += f'<li>Couverture du livre. <span>{typo("Les Amis de l’Histoire du Pays Vizillois, 2015.")}</span></li>'
pages['mentions-legales.html'] = page('mentions-legales.html', 'Mentions légales et crédits', "Éditeur, hébergeur, données personnelles, sources des textes et origine des images du feuilleton de Basile Bonnardon.", f'''<div class="bande mentions"><h1>Mentions légales et crédits</h1>
<div class="blocs">
<section><h2>Éditeur</h2><p>Les Amis de l’Histoire du Pays Vizillois, association régie par la loi du 1<sup>er</sup>{N}juillet 1901.</p><p>Directeur de la publication{N}: Michel Thuillier</p><p>325 rue de la République, 38220{N}Vizille</p><p><a href="tel:+33684550668">06 84 55 06 68</a></p><p><a href="mailto:amis-histoire-vizille@laposte.net">amis-histoire-vizille@laposte.net</a></p></section>
<section><h2>Hébergeur</h2><p>GitHub, Inc.</p><p>88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis</p><p><a href="tel:+18774484820">+1 877 448 4820</a></p></section>
<section><h2>Données personnelles</h2><p>{typo("Ce site ne dépose aucun cookie, ne mesure pas sa fréquentation et ne contient aucun formulaire. Pour des raisons de sécurité, l'hébergeur enregistre l'adresse IP des visiteurs.")}</p></section>
<section><h2>Textes</h2><p>{typo("Les épisodes sont rédigés d'après <cite>Les mémoires de Basile Bonnardon</cite>, publiés en 2015 par l'association. La transcription et les explications sont de Pierre Causse et Robert Aillaud.")}</p></section>
</div>
<h2 class="rubrique">Crédits des images</h2><ul class="credits">{credits}</ul></div>''', '', 'accueil', "Vizille vers 1835, lithographie d'Alexandre Debelle.")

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
