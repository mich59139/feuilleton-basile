# Ce que le volet montre pendant la lecture : à chaque passage, une carte, une gravure, un tableau, une photographie ou un objet.
#
# Un passage : (début du paragraphe, vue). Les vues :
#   C(étiquette, lieux, réglages)  la carte ; réglages expliqués dans carte.py
#   V(image, de, vers)             une image plein cadre ; de et vers : point visé au début puis à la fin de la lecture (x, y, de 0 à 1)
#   L(image, de, vers)             la même, vue dans le rond d'une lunette
#   T(image, image)                deux bandes de tissu côte à côte
#   O((objet, mouvement, x, y, largeur, hauteur), ...)   des objets détourés sur la couleur de l'épisode ; centre et taille maximale, en part du volet
# Les images sont dans images/vues (NOM.webp et NOM-p.webp pour les petits écrans), les objets dans images/objets.

def C(ou, lieux, **r): return dict(k='carte', ou=ou, lieux=lieux, r=r)
def V(nom, de=(.5, .5), vers=None): return dict(k='image', n=[nom], de=de, vers=vers or de)
def L(nom, de, vers): return dict(k='lunette', n=[nom], de=de, vers=vers)
def T(a, b): return dict(k='toiles', n=[a, b])
def O(*o, leg=None): return dict(k='objets', o=o, leg=leg)

RM = 'Rijksmuseum, Amsterdam'
ALBUM = '<cite>Album du Dauphiné</cite>'
CC = ' <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.fr">CC BY-SA 4.0</a>, recadrée'
LUYKEN = 'Gravure de Jan Luyken, 1694, ' + RM
BOODT = "Anselmus de Boodt, vers 1600, " + RM

# nom : (légende, crédit)
IMAGES = {
 'mesage': ("Église romane de Notre-Dame-de-Mésage.", 'Photographie de <a href="https://commons.wikimedia.org/wiki/File:ND-M%C3%A9sage-St-Firmin-%C3%A9glise.JPG">DoucF</a>, 2013,' + CC),
 'vizille': ("Vizille vers 1835, une dizaine d'années après l'incendie.", "Lithographie d'Alexandre Debelle, " + ALBUM),
 'wagram': ("La bataille de Wagram, le 6 juillet 1809.", "Gravure de François-Louis Couché et Pigeot, vers 1810, " + RM),
 'tailleur': ("L'atelier d'un tailleur.", LUYKEN),
 'cordier': ("Un cordier tord le chanvre en reculant pas à pas.", LUYKEN),
 'procession': ("La procession de la Fête-Dieu. Le dais s'avance à gauche.", "Gravure de l'atelier de Bernard Picart, 1725, " + RM),
 'bapteme': ("Un baptême au XVIII<sup>e</sup> siècle.", "Gravure de l'atelier de Bernard Picart, vers 1725, " + RM),
 'premol': ("Les ruines de la chartreuse de Prémol, vers 1835.", "Lithographie de Victor Cassien, " + ALBUM),
 'laffrey': ("Le grand lac de Laffrey.", 'Photographie de <a href="https://commons.wikimedia.org/wiki/File:Grand_Lac_de_Laffrey_depuis_le_sud_en_juin_2019.jpg">Jean-Paul Corlin</a>, 2019,' + CC),
 'chateau-2026': ("Le château de Vizille en novembre 2026.", 'Photographie d’<a href="https://commons.wikimedia.org/wiki/File:Ch%C3%A2teau_de_Vizille_et_mus%C3%A9e_de_la_R%C3%A9volution_fran%C3%A7aise,_depuis_le_sud-est,_Vizille,_2026.jpg">Antimuonium</a>,' + CC),
 'coquillages': ("Une pyramide de coquillages.", "Tableau de Henricus Franciscus Wiertz, 1809, " + RM),
 'toile-1': ("Deux bordures de fleurs dessinées pour des toiles imprimées.", "Projets de la manufacture de Jouy-en-Josas, vers 1800, " + RM),
 'toile-2': None,
 'pavillon': ("Un pavillon du château de Vizille, avant 1914.", 'Photographie d’Émile Duchemin. Source <a href="https://gallica.bnf.fr/ark:/12148/btv1b106678588">gallica.bnf.fr</a> / Bibliothèque nationale de France'),
 'menuisier': ("L'atelier d'un menuisier.", LUYKEN),
 'cabaret': ("Des chanteurs au cabaret.", "Gravure de Richard Earlom, 1768, d'après Egbert van Heemskerck, " + RM),
 'clocher': ("L'église de Séchilienne au milieu de son cimetière, en 1902.", 'Photographie d’Émile Duchemin, assombrie. Source <a href="https://gallica.bnf.fr/ark:/12148/btv1b10667890b">gallica.bnf.fr</a> / Bibliothèque nationale de France'),
 'apothicaire': ("Un apothicaire broie ses remèdes.", LUYKEN),
 'brocherie': ("La rue Brocherie aujourd'hui.", 'Photographie de <a href="https://commons.wikimedia.org/wiki/File:Rue_Brocherie.jpg">JPC38</a>, 2021,' + CC),
 'toilette': ("Une dame à sa toilette, comme vue à travers la lunette.", "Gravure de Philippus Velijn, 1819, d'après Philip van Dijk, " + RM),
 'chirurgien': ("Un chirurgien panse un blessé.", LUYKEN),
 'coche': ("Un coche d'eau et son cheval de halage, en Hollande.", "Gravure de Reinier Zeeman, vers 1653, " + RM),
 'boilly': ("L'arrivée d'une diligence à Paris, dans la cour des Messageries.", "Tableau de Louis-Léopold Boilly, 1803, musée du Louvre"),
 'arbre2': ("La plantation d'un arbre de la liberté à Delft, en 1795.", "Gravure de Johannes Jelgerhuis, " + RM),
 'palais-royal': ("La promenade au jardin du Palais-Royal, tout près du Théâtre-Français, en 1787.", "Gravure en couleurs de Louis Le Cœur, d'après Claude-Louis Desrais, " + RM),
 'paris': ("Paris vu du Pont-Neuf.", "Vue d'optique du XVIII<sup>e</sup> siècle"),
 'tourte': ("Un dindon empaillé trône sur la tourte du banquet.", "Pieter Claesz, « Nature morte à la tourte à la dinde », 1627, " + RM),
 'napoleon': ("Napoléon en costume du sacre.", "Atelier de François Gérard, vers 1805-1815, " + RM),
 'fusees': ("Tir de fusées à la Congreve depuis des chaloupes.", "Planche de William Congreve, Londres, 1827"),
 'brune': ("Le maréchal Brune.", "Lithographie de Jules David, XIX<sup>e</sup> siècle, " + RM),
 'boulanger': ("Un boulanger pétrit sa pâte.", LUYKEN),
 'livres': ("Des livres abandonnés sur une table, à côté d'un petit pain.", "Jan Lievens, « Nature morte aux livres », vers 1630, " + RM),
 'table': ("Une table bien garnie, d'où vient le pain de l'affiche.", "Floris van Dijck, « Nature morte aux fromages », vers 1615, " + RM),
 'charite': ("Une salle de l'hôpital de la Charité, à Paris.", "Gravure d'Abraham Bosse, vers 1640, " + RM),
 'loge2': ("Une assemblée de francs-maçons au XVIII<sup>e</sup> siècle.", "Gravure de Jacob Folkema, 1738, d'après Louis-Fabrice Dubourg, " + RM),
 'lafontaine': ("Le docteur Lafontaine en habit bleu et la dame au ruban rose, sans doute son épouse, en 1797.", "Kazimierz Wojniakowski, « Réunion dans un parc », détail, musée national de Varsovie"),
 'varsovie': ("Varsovie en 1804. Au loin, un pont de bateaux traverse la Vistule.", "Aquarelle de Zygmunt Vogel, musée national de Varsovie"),
}

# légendes des objets
PIECES = {
 'livre': ("Le livre tiré de cette copie, publié en 2015 par l'association.", '<a href="le-livre.html">Se procurer le livre</a>'),
 'chauve1': ("Une chauve-souris.", "Aquarelle d'" + BOODT),
 'bicorne': ("Un bicorne porté vers 1830.", RM),
 'portrait': ("Basile Bonnardon.", "Interprétation de Michel Thuillier, d'après le tableau de famille"),
 'mousquetaire': ("Un soldat du temps de Jacques Bonnardon.", "Gravure de l'atelier de Jacques de Gheyn, vers 1600, " + RM),
 'vaccin': ("Une médaille de 1809 pour les médecins qui vaccinaient contre la variole. Basile Bonnardon recevra la sienne en 1836.", "Hendrik de Heus, Amsterdam, " + RM),
 'fauteuil': ("Un fauteuil de malade, meuble miniature d'une maison de poupée.", "Amsterdam, vers 1700, " + RM),
 'montre': ("Une montre en argent.", "Hermanus Reijnders, Arnhem, vers 1740, " + RM),
 'roussette': ("La roussette, petit squale dont la peau servait à polir le bois.", "Aquarelle d'" + BOODT),
 'chauves': ("Un oreillard et une noctule.", "Aquarelles d'" + BOODT),
 'hibou': ("Un hibou grand-duc.", "Aquarelle d'" + BOODT),
 'pot': ("Un pot de pharmacie pour le sirop diacode, à base de pavot.", "Faïence de Delft, vers 1770, " + RM),
 'barometre': ("Un baromètre de la fin du XVIII<sup>e</sup> siècle.", "A. Bazerga, vers 1790, " + RM),
 'ecu': ("Un écu de six livres, frappé en 1792.", RM),
 'dindon': ("Le dindon.", "Planche coloriée de Joseph Scholz, XIX<sup>e</sup> siècle, " + RM),
 'bombe': ("Une grenade du XVII<sup>e</sup> siècle.", RM),
 'croix': ("La croix d'officier de la Légion d'honneur, vers 1810.", RM),
 'pistolets': ("Une paire de pistolets de Jean Lepage, armurier de Paris, 1808. Un nécessaire de poche en cuivre doré, vers 1750.", RM),
 'pain': ("Du pain, enfin.", "Détail d'un tableau de Floris van Dijck, vers 1615, " + RM),
 'piano': ("Le piano de la reine Hortense, construit à Paris par les frères Erard en 1808.", RM),
 'traineau': ("Un traîneau en papier découpé et colorié.", "Vers 1800, " + RM),
 'danseur': ("Costumes de bal à la mode de Paris, en 1800 et en 1805.", "Planches du « Journal des dames et des modes », " + RM),
 'chocolat': ("Une tasse à chocolat et son couvercle.", "Porcelaine peinte à La Haye, vers 1780, " + RM),
}

VERS_PARIS = 'grenoble-lyon lyon-chalon chalon-paris'
RECITS = {
 'prologue': [
  ("Un couple de retraités", V('mesage', (.25, .5), (.6, .5))),
  ("L'homme qui leur ouvre", C("Notre-Dame-de-Mésage", 'mesage vizille', z=-.4)),
  ("Ces visiteurs, Pierre et Anne-Marie Causse", O(('livre', 'monte', .5, .5, .62, .84))),
  ("Le journal d'origine", V('vizille', (.2, .5), (.8, .5))),
  ("Un pensionnaire de quinze ans", O(('chauve1', 'vole', .5, .46, .92, .7))),
  ("Un jeune chirurgien suit", V('wagram', (.05, .5), (.6, .5))),
  ("Un premier adjoint au maire", O(('bicorne', 'coiffe', .5, .5, .84, .8))),
  ("Ces trois hommes", O(('portrait', 'leve', .5, 1, 1.02, .92))),
  ("Avec lui, ce feuilleton", C("De village en village", 'vizille jarrie livet laffrey vaulnaveys ~mesage sechilienne ~stjean', z=-1)),
 ],
 'episode-1': [
  ("Tout commence par une lettre", C("De Paris à Vizille", 'f-vizille f-paris f-vinay', r='-chalon-paris -lyon-chalon -grenoble-lyon grenoble-vizille')),
  ("Son fils, tailleur d'habits", V('tailleur', (.5, .2), (.5, .8))),
  ("Son petit-fils, Jacques", V('cordier', (.5, .3), (.5, .8))),
  ("Consul de Vizille", V('procession', (0, .5), (.8, .5))),
  ("En 1778, depuis la foire", C("Beaucaire", 'f-beaucaire f-vizille', r='vizille-beaucaire')),
  ("Chacun fonde l'une", C("Vaulnaveys", 'vaulnaveys=Vaulnaveys,_domaine_de_Saint-Georges vizille', z=-.4)),
  ("Basile gardait précieusement", O(('mousquetaire', 'monte', .5, .52, .8, .94))),
 ],
 'episode-2': [
  ("Vizille, 28 juillet 1786", C("Vizille", 'vizille vaulnaveys villard', z=-1, o='berceau@vizille')),
  ("Le lendemain, l'enfant", V('bapteme', (.35, .5), (.75, .5))),
  ("Les véritables parrain et marraine", C("Prémol", 'premol vizille', z=-.4)),
  ("Quand la Révolution ferme", V('premol', (.9, .5), (.3, .5))),
  ("Des années plus tard", C("Lyon et la Bourgogne", 'f-vizille f-lyon f-bourgogne', z=-.4)),
  ("Dans son entourage", O(('portrait', 'leve', .5, 1, 1.02, .92))),
 ],
 'episode-3': [
  ("Jusqu'à l'âge de quatre ans", O(('vaccin', 'roule', .5, .5, .76, .78))),
  ("L'enfant est laissé", C("La Bergogne", 'bergogne lac vizille', z=-.6)),
  ("L'enfant survit.", V('laffrey', (.85, .5), (.35, .5))),
  ("Basile va avoir deux ans", C("Le château de Vizille", 'chateau', z=.6)),
  ("Son père, Pierre Bonnardon", V('chateau-2026', (.1, .5), (.6, .5))),
  ("La famille connaît alors", C("Le mas du Paillet", 'paillet vizille', z=-.2)),
  ("En 1793, l'hospice", V('coquillages', (.5, .95), (.5, .1))),
 ],
 'episode-4': [
  ("Pierre Bonnardon soigne", C("De Briançon à Vizille", 'vizille briancon lautaret bourg', r='briancon-vizille', z=-1)),
  ("Depuis longtemps, un asthme", C("De Prémol à Vizille", 'vizille premol', z=-.4)),
  ("C'est un véritable chef-d'œuvre", O(('fauteuil', 'tombe', .5, .52, .74, .9))),
  ("Il annonce l'heure", C("Vizille", 'vizille', z=.3)),
  ("Puis il lui remet", O(('montre', 'balance', .5, .46, .74, .9))),
 ],
 'episode-5': [
  ("À quatorze ans, après la mort", C("La manufacture du château", 'chateau=La_manufacture_du_château', z=.6)),
  ("Les graveurs taillent", T('toile-1', 'toile-2')),
  ("Le frère cadet", V('pavillon', (.75, .5), (.45, .5))),
  ("Un jour, l'Arnold cadet", O(('roussette', 'nage', .5, .48, .96, .8))),
  ("Le chef menuisier", V('menuisier', (.5, .2), (.5, .8))),
 ],
 'episode-6': [
  ("Juge de paix à La Mure", C("De La Mure à Séchilienne", 'sechilienne lamure vizille', z=-1)),
  ("Son frère aîné vient", V('cabaret', (.55, .5), (.3, .5))),
  ("Reste à sortir la nuit", C("La cure et le cimetière", 'sechilienne', z=.7)),
  ("Mais la cure est bâtie", V('clocher', (.9, .5), (.35, .5))),
  ("Seul parmi les tombes", O(('chauve2', 'vole2', .34, .27, .66, .5), ('chauve1', 'vole', .56, .66, .84, .6), leg='chauves')),
  ("Plus d'un demi-siècle", O(('hibou', 'surgit', .5, 1, .8, .88))),
  ("La peur s'émousse", C("Le retour à Vizille", 'vizille sechilienne', r='-vizille-sechilienne', z=-.3)),
 ],
 'episode-7': [
  ("Renvoyé de Séchilienne", C("De Séchilienne à Grenoble", 'grenoble sechilienne vizille premol', r='sechilienne-grenoble', z=-1)),
  ("Cet ancien frère lai", V('apothicaire', (.5, .15), (.5, .85))),
  ("Ce nom est connu", O(('pot', 'monte', .5, .5, .66, .88))),
  ("M. Liotard aimerait former", V('brocherie', (.4, .7), (.6, .2))),
  ("Il aime en revanche sa chambre", O(('barometre', 'leve', .5, .5, .4, .96))),
  ("Le petit télescope", L('toilette', (.1, .08), (.62, .5))),
  ("Au bout de huit mois", V('chirurgien', (.5, .2), (.5, .8))),
 ],
 'episode-8': [
  ("Début novembre 1802", C("De Grenoble à Lyon", 'f-lyon f-grenoble', r='grenoble-lyon', z=.4, o='diligence@f-lyon')),
  ("Après une journée de repos", V('coche', (0, .5), (1, .5))),
  ("À Trévoux puis à Mâcon", C("Sur la Saône", 'f-macon f-trevoux f-chalon f-lyon', r='lyon-chalon', p='grenoble-lyon', z=.4)),
  ("De Chalon-sur-Saône", V('boilly', (.1, .5), (.55, .5))),
  ("Les arbres de la liberté", V('arbre2', (.05, .5), (.8, .5))),
  ("Basile ne s'émeut", C("Sens", 'f-sens f-paris f-chalon', r='chalon-paris', p='grenoble-lyon lyon-chalon')),
  ("Le soir même de l'arrivée", C("Le Théâtre-Français", 'p-theatre p-messageries', z=.2)),
  ("Un guide leur fait payer", O(('ecu', 'roule', .5, .5, .78, .78))),
  ("Au retour, sans guide", V('palais-royal', (0, .5), (.85, .5))),
  ("Deux jours plus tard", C("Près du Luxembourg", 'p-fosses p-luxembourg p-ecole', z=.4)),
 ],
 'episode-9': [
  ("À la fin de l'épisode 7", C("De Vizille à Grenoble", 'vizille grenoble', z=-.8)),
  ("Tout part d'une rencontre", C("Allos et Digne", 'f-allos f-digne f-grenoble', z=0)),
  ("La mère de Basile, enchantée", V('paris', (.2, 1), (.65, 1))),
  ("Avant le départ, la mère", V('tourte', (.1, .5), (.8, .5))),
  ("Le jour venu, Colin", C("De Vizille à Eybens", 'eybens vizille grenoble', r='vizille-eybens')),
  ("Au moment de la séparation", O(('dindon', 'surgit', .5, 1, .94, .82))),
  ("Basile s'en amuse", C("La route de Paris", 'f-paris f-grenoble', r=VERS_PARIS)),
 ],
 'episode-10': [
  ("Boulogne-sur-Mer, octobre 1806", C("Boulogne-sur-Mer", 'b-hopital', z=-.2)),
  ("Après trois ans d'études", V('napoleon', (.5, .55), (.5, .02))),
  ("Affecté d'abord à Strasbourg", C("De Strasbourg à Boulogne", 'f-boulogne f-strasbourg f-paris f-amiens', r='strasbourg-paris paris-boulogne')),
  ("Sur les hauteurs de Pont-de-Briques", C("Pont-de-Briques", 'b-port b-camp b-flotte', z=-1)),
  ("Dans la nuit du 8 au 9 octobre", O(('bombe', 'tombe', .5, .52, .8, .84))),
  ("Le canon d'alarme tonne", V('fusees', (.05, .5), (.75, .5))),
  ("Les autres chirurgiens", V('brune', (.5, .5))),
  ("Basile se voit déjà décoré", O(('croix', 'balance', .5, .46, .6, .92))),
 ],
 'episode-11': [
  ("Printemps 1807, faubourgs", V('boulanger', (.5, .2), (.5, .8))),
  ("Partis de Boulogne le 5 mars", C("De Boulogne à Mayence", 'f-mayence f-boulogne ~f-stomer f-valenciennes ~f-givet f-luxembourg ~f-treves', r='boulogne-mayence')),
  ("À Mayence, un nouvel ordre", C("Mayence", 'e-mayence e-thorn', z=-1)),
  ("À Francfort, le jeune homme", O(('pistolets', 'glisse', .46, .3, .84, .5), ('necessaire', 'monte', .6, .7, .44, .54), leg='pistolets')),
  ("En chemin, les conscrits", C("De Francfort à Cassel", 'e-cassel e-francfort', r='francfort-cassel', p='mayence-francfort', z=-.2)),
  ("Passé Berlin, le pays", C("De Cassel à Thorn", 'e-thorn e-berlin e-cassel', r='cassel-berlin berlin-thorn', p='mayence-francfort francfort-cassel')),
  ("Ils sont douze jeunes chirurgiens", C("De Thorn à Varsovie", 'e-varsovie e-thorn', r='thorn-varsovie', p='cassel-berlin berlin-thorn', z=0)),
  ("Basile avait conservé quelques livres", V('livres', (.75, .5), (.12, .5))),
  ("Ils ont droit à des rations", V('table', (.05, .5), (.95, .5))),
  ("À Varsovie enfin", O(('pain', 'roule', .5, .5, .86, .8))),
 ],
 'episode-12': [
  ("Hiver 1807-1808, autour", C("Varsovie", 'v-vistule v-praga', c='v-wola v-hopital', z=-1.4)),
  ("Il est arrivé au printemps", C("L'hôpital de l'Enfant-Jésus", 'v-hopital', z=.2)),
  ("Les besoins de la guerre", V('charite', (.2, .5), (.8, .5))),
  ("M. Fontaine, médecin en chef", O(('piano', 'glisse', .5, .52, .9, .88))),
  ("Au bout de quatre mois", V('loge2', (.1, .5), (.9, .5))),
  ("Les mémoires ne donnent", V('lafontaine', (.1, .5), (.6, .5))),
  ("Le grand froid dure trois mois", O(('traineau', 'glisse', .5, .54, .98, .7))),
  ("Les chevaux sont toujours", V('varsovie', (.95, .5), (.05, .5))),
  ("À Varsovie, les familles nobles", O(('danseur', 'danse', .3, .47, .5, .84), ('danseuse', 'danse2', .7, .55, .5, .84), leg='danseur')),
  ("La bonne société se retrouve", O(('chocolat', 'monte', .5, .54, .88, .8))),
 ],
}
