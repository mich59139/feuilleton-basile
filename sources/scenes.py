# Une scène par épisode : un paysage d'époque imprimé en noir sur une couleur, un objet du récit rendu géant,
# puis le premier plan du paysage par-dessus l'objet.
# nuit : le paysage est imprimé en négatif, en clair sur la couleur, et il neige
# titre : lignes du titre, avec leur retrait (en em) ; corps : taille du titre pour une affiche large de 1080
# pays : fichier de images/scenes, l et h ses dimensions ; objets : (fichier de images/objets, x, y, largeur, rotation), en pixels du paysage,
#   avec au besoin une autre place (x, y, largeur) sur les écrans larges
# affiche : (agrandissement, point visé de gauche à droite, hauteur si ce n'est pas 1204) ; large : (part du paysage où le titre s'arrête, largeur du titre en cadratins, largeur du paysage en % de l'écran)
ALBUM = '<cite>Album du Dauphiné</cite>'
RM = 'Rijksmuseum, Amsterdam'
S = {
 'accueil': dict(titre=['Basile', 'Bonnardon\u00a0:', 'le feuilleton'], corps=150, fond='#8eacd8', encre='#17233f', pays='vizille', l=2000, h=1369, objets=[('portrait', 330, -190, 980, 0)], affiche=(1.25, .41, 1500), large=(.12, 5.57, 60),
  leg="Basile Bonnardon veille sur Vizille.",
  cred="Lithographie d'Alexandre Debelle, vers 1835, " + ALBUM + ". Portrait interprété par Michel Thuillier d'après le tableau de famille"),
 'vie': dict(titre=['La vie', 'de Basile', 'Bonnardon'], corps=168, fond='#c3b2df', encre='#17233f', pays='', l=960, h=1054, objets=[('portrait', 0, 0, 960, 0)], affiche=(.86, .418, 1490), large=(.17, 5.19, 48),
  leg="Basile Bonnardon âgé.", cred="Interprétation de Michel Thuillier, d'après le tableau de famille reproduit sur la couverture du livre"),
 'livre': dict(titre=['Les mémoires', 'de Basile', 'Bonnardon'], corps=150, fond='#f2a04e', encre='#17233f', pays='cornage', l=1199, h=688, objets=[('livre', 440, -190, 520, 0)], affiche=(1.32, .56, 1510), large=(.33, 6.2, 63),
  leg="Un exemplaire géant dans la plaine de Vizille.", cred="Lithographie de Victor Cassien, vers 1835, " + ALBUM),
 'prologue': dict(titre=['Printemps', ('1975', .44)], corps=196, fond='#8fb9a8', encre='#17233f', pays='st-firmin', l=1135, h=826, objets=[('bicorne', 120, 34, 700, 0)], affiche=(1.03, .49), large=(.17, 4.77, 65),
  leg="Le bicorne d'un officier de santé derrière l'église Saint-Firmin, à Notre-Dame-de-Mésage. Vizille est au fond de la plaine.",
  cred='Photographie d’Émile Duchemin, avant 1914. Source <a href="https://gallica.bnf.fr/ark:/12148/btv1b10119084f">gallica.bnf.fr</a> / Bibliothèque nationale de France. Bicorne porté vers 1830, ' + RM),
 'episode-1': dict(titre=['Les origines', ('de la famille', .1)], corps=168, fond='#e8876b', encre='#17233f', pays='cornage', l=1199, h=688, objets=[('mousquetaire', 430, -105, 455, 0)], affiche=(1.32, .52), large=(.35, 5.42, 66),
  leg="Un soldat du temps de Jacques Bonnardon dans la plaine de Vizille.",
  cred="Lithographie de Victor Cassien, vers 1835, " + ALBUM + ". Gravure de l'atelier de Jacques de Gheyn, vers 1600, " + RM),
 'episode-2': dict(titre=['La naissance', 'de Basile', 'Bonnardon'], corps=140, fond='#e7a9b4', encre='#17233f', pays='premol', l=1199, h=888, objets=[('berceau', 92, 104, 436, 0, 470, -92, 470)], affiche=(1.02, .49), large=(.12, 5.19, 63),
  leg="Un berceau derrière les ruines de la chartreuse de Prémol.",
  cred="Lithographie de Victor Cassien, vers 1835, " + ALBUM + ". Berceau fait en Inde vers 1700, " + RM),
 'episode-3': dict(titre=['Une enfance', 'sous la', 'Révolution'], corps=150, fond='#7dbfc4', encre='#17233f', pays='laffrey', l=1196, h=788, objets=[('nautile', 318, 112, 520, 0)], affiche=(1.18, .48), large=(.3, 5.5, 66),
  leg="Un coquillage, en souvenir de la niche de l'hospice, échoué au bord du grand lac de Laffrey.",
  cred="Lithographie d'Alexandre Debelle, 1839, " + ALBUM + ". Nautile gravé par Wenceslaus Hollar vers 1650, " + RM),
 'episode-4': dict(titre=['La dernière', 'nuit', 'du père'], corps=164, fond='#e3c98b', encre='#17233f', pays='briancon', l=1199, h=838, objets=[('fauteuil', 690, -52, 300, 0)], affiche=(1.12, .5), large=(.4, 5.25, 66),
  leg="Un fauteuil de malade au-dessus de Briançon.",
  cred="Lithographie d'Alexandre Debelle, vers 1835, " + ALBUM + ". Fauteuil d'une maison de poupée d'Amsterdam, vers 1700, " + RM),
 'episode-5': dict(titre=['L’apprenti', ('graveur', .18)], corps=196, fond='#8aa9d6', encre='#17233f', pays='chateau', l=1199, h=848, objets=[('roussette', 190, 112, 880, 0)], affiche=(1.12, .5), large=(.165, 4.76, 62),
  leg="La « peau de chien » vient de ce petit squale, la roussette, en visite au château de Vizille.",
  cred="Lithographie de Victor Cassien, vers 1835, " + ALBUM + ". Aquarelle d'Anselmus de Boodt, vers 1600, " + RM),
 'episode-6': dict(titre=['Les nuits de', 'Séchilienne'], corps=182, fond='#5768a9', encre='#f6efe0', pays='sechilienne', l=1144, h=804, objets=[('chauve2', 10, 150, 440, -12, 172, -14, 390), ('chauve1', 560, 95, 600, 9)], affiche=(1.16, .5), large=(.13, 5.2, 62),
  leg="Deux chauves-souris, un oreillard et une noctule, autour du clocher de Séchilienne.",
  cred='Photographie d’Émile Duchemin, 1902. Source <a href="https://gallica.bnf.fr/ark:/12148/btv1b10667890b">gallica.bnf.fr</a> / Bibliothèque nationale de France. Aquarelles d’Anselmus de Boodt, vers 1600, ' + RM),
 'episode-7': dict(titre=['La tour', 'de la rue', 'Brocherie'], corps=150, fond='#f0b48a', encre='#17233f', pays='grenoble', l=1199, h=792, objets=[('barometre', 938, -150, 162, 0)], affiche=(1.3, .62), large=(.4, 4.63, 66),
  leg="Un baromètre en guise de tour, au bord de l'Isère à Grenoble.",
  cred="Lithographie d'Alexandre Debelle, vers 1835, " + ALBUM + ". Baromètre d'A. Bazerga, vers 1790, " + RM),
 'episode-8': dict(titre=['Le voyage', ('de Paris', .18)], corps=214, fond='#a9b86c', encre='#17233f', pays='paris', l=2000, h=1097, objets=[('diligence', 455, 412, 1090, 0)], affiche=(1.75, .5), large=(.4, 4.31, 66),
  leg="Une diligence sur les toits de Paris, vus du Pont-Neuf.",
  cred="Vue d'optique du XVIII<sup>e</sup> siècle. Diligence gravée vers 1830, " + RM),
 'episode-9': dict(titre=['Le paquet', ('de Colin', .16)], corps=214, fond='#e9b53c', encre='#17233f', pays='porte-de-bonne', l=1199, h=768, objets=[('dindon', 215, -64, 800, 0)], affiche=(1.111, .5), large=(.2, 4.46, 64),
  leg="Un dindon derrière la porte de Bonne, à Grenoble.",
  cred="Lithographie d'Alexandre Debelle, vers 1835, " + ALBUM + ". Planche coloriée de Joseph Scholz, XIX<sup>e</sup> siècle, " + RM),
 'episode-10': dict(titre=['Le baptême', 'du feu'], corps=184, fond='#c23f2b', encre='#f6efe0', pays='boulogne', l=2000, h=1392, objets=[('bombe', 735, 238, 640, 24)], affiche=(1.25, .5), large=(.35, 5.23, 66),
  leg="Une bombe sur le port de Boulogne-sur-Mer.",
  cred="Lithographie de Jean-Baptiste Arnout, 1847. Grenade du XVII<sup>e</sup> siècle, " + RM),

 'episode-11': dict(titre=['Huit jours', ('sans pain', .58)], corps=212, fond='#a9c6da', encre='#17233f', pays='varsovie', l=2000, h=1120, objets=[('pain', 548, 133, 903, 0)], affiche=(1.333, .5), large=(.1, 4.68, 65),
  leg="Un pain en guise de soleil sur Varsovie.",
  cred="Vue d'optique du XVIII<sup>e</sup> siècle et détail d'un tableau de Floris van Dijck, vers 1615, " + RM),
 'episode-12': dict(titre=['Un hiver', ('à Varsovie', .1)], corps=205, fond='#1f5163', encre='#f6efe0', pays='varsovie-nuit', nuit=True, l=2000, h=1254, objets=[('traineau', 62, 306, 1195, 0, 108, 330, 1165)], affiche=(1.12, .4465), large=(.05, 4.72, 65),
  leg="Un traîneau sort de Varsovie et file sur la Vistule gelée.",
  cred="Aquarelle de Zygmunt Vogel, 1804, imprimée en négatif, musée national de Varsovie. Traîneau en papier découpé et colorié, vers 1800, " + RM),
}
# proportions (hauteur / largeur) des objets, pour réserver la place au-dessus du paysage
OBJETS = {'traineau': 573/1400, 'pain': 813/845, 'livre': 1050/764, 'bicorne': 878/900, 'mousquetaire': 1172/760, 'berceau': 723/900, 'nautile': 841/900, 'fauteuil': 1000/640, 'roussette': 384/1100, 'chauve1': 405/900, 'chauve2': 353/800,
          'barometre': 1454/400, 'diligence': 428/1300, 'dindon': 995/1100, 'bombe': 889/760, 'portrait': 1054/960,
          'montre': 1280/1029, 'hibou': 964/724, 'pistolets': 581/950, 'necessaire': 1206/921, 'piano': 1280/1117, 'chocolat': 994/1191, 'croix': 1222/574, 'pot': 1170/748, 'vaccin': 719/720, 'ecu': 1128/1129,
          'danseur': 1300/829, 'danseuse': 1300/811}


def calques(i, racine='', attr=''):
    """Les trois couches d'une scène : paysage, objets, premier plan."""
    s = S[i]; l, h = s['l'], s['h']; o = ''
    for n, x, y, w, rot, *ailleurs in s['objets']:
        X, Y, W = ailleurs or (x, y, w); pc = lambda v, d: f'{v / d * 100:.2f}%'.replace('.00%', '%')
        place = f'--a:{pc(x, l)};--b:{pc(y, h)};--c:{pc(w, l)};' + (f'--A:{pc(X, l)};--B:{pc(Y, h)};--C:{pc(W, l)};' if ailleurs else '') + (f'--r:{rot}deg;' if rot else '')
        o += f'<img class="obj o-{n}" src="{racine}images/objets/{n}.webp" alt="" style="{place[:-1]}"{attr}>'
    return f'<div class="pays{" nuit" if s.get("nuit") else ""}">' + ('<i class="ciel"></i>' if s['pays'] else '') + o + ('<i class="devant"></i>' if s['pays'] else '') + ('<i class="neige"></i>' if s.get('nuit') else '') + '</div>'


def variables(i, racine=''):
    s = S[i]; k, fx, haut_affiche = (*s['affiche'], 1204)[:3]; o, em, v = s['large']; marge = round(.02 * s['l'])
    haut = lambda ys: max([0] + [marge - y for y in ys]) if s['pays'] else 0
    t = haut([o[2] for o in s['objets']]); T = haut([o[6] if len(o) > 5 else o[2] for o in s['objets']])
    return (f"--f:{s['fond']};--e:{s['encre']};--k:{k};--x:{fx};--haut:{haut_affiche};--o:{o};--em:{em};--n:{len(s['titre'])};--v:{v}vw;--corps:{s['corps']};--l:{s['l']};--h:{s['h']};--t:{T}"
            + (f";--vue:url({racine}images/scenes/{s['pays']}.jpg);--masque:url({racine}images/scenes/{s['pays']}.webp)" if s['pays'] else ''))


def lignes(i):
    return ''.join(f'<span style="margin-left:{l[1]}em">{l[0]}</span> ' if isinstance(l, tuple) else f'<span>{l}</span> ' for l in S[i]['titre']).strip()
