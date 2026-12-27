# Ce que les cartes montrent : les périodes, la carte complète et les parcours guidés. Les étapes de chaque épisode sont dans vues.py.
# Les positions des lieux et des routes sont dans cartes.json (en pixels de chaque carte).
#
# Une étape :
#   lieux : noms séparés par des espaces, le premier est mis en valeur ; « lieu=Autre_nom » change le nom affiché ; « ~lieu » : nom masqué sur les petits écrans
#   r : route parcourue à ce moment ; p : routes déjà faites (un signe - devant une route la fait lire à l'envers)
#   z : grossissement maximal (0 : taille réelle de la carte, -1 : moitié, -2 : quart) ; c : lieux à garder dans le cadre sans les nommer
#   o : objet posé sur la carte, sous la forme objet@lieu

FONDS = {
 'dauphine': dict(nom="Autour de Vizille", titre="Carte de Cassini, exemplaire du roi, XVIII<sup>e</sup> siècle", sur="Archives nationales et IGN",
   cred="Carte de France de Cassini reconstituée en une version numérique de haute qualité, 2025, Archives nationales et IGN, issue de la numérisation des planches originales : Archives nationales (France), Bibliothèque, E/III/200"),
 'france': dict(nom="Les routes de France", titre="Carte itinéraire de la République française, Louis Capitaine, vers 1800", sur="Bibliothèque publique de Boston",
   cred='<a href="https://www.digitalcommonwealth.org/search/commonwealth:xg94j197f">Leventhal Map &amp; Education Center</a>, bibliothèque publique de Boston'),
 'paris': dict(nom="Paris", titre="Plan géométral de Paris, Robert de Vaugondy et Delamarche, 1797", sur="Bibliothèque publique de Boston",
   cred='<a href="https://www.digitalcommonwealth.org/search/commonwealth:6w924q228">Leventhal Map &amp; Education Center</a>, bibliothèque publique de Boston'),
 'boulogne': dict(nom="Boulogne-sur-Mer", titre="Plan anglais du port de Boulogne, J. Russell, Londres, 1804", sur="Bibliothèque publique de Boston",
   cred='<a href="https://www.digitalcommonwealth.org/search/commonwealth:0p09f970d">Leventhal Map &amp; Education Center</a>, bibliothèque publique de Boston'),
 'europe': dict(nom="De Paris à Varsovie", titre="Carte d'Allemagne avec les routes de poste de Paris à Varsovie, F. L. Güssefeld, Weimar, 1811", sur="Bibliothèque Sainte-Geneviève, Paris",
   cred='<a href="https://archive.org/details/FOLLAROQ1503NOR0001">Bibliothèque Sainte-Geneviève</a>, Paris'),
 'varsovie': dict(nom="Varsovie", titre="Plan de Varsovie, Rizzi Zannoni, 1772", sur="Musée national de Varsovie",
   cred='<a href="https://cyfrowe.mnw.art.pl/pl/zbiory/998887">Musée national de Varsovie</a>'),
}

NOMS = {
 'vizille': "Vizille", 'chateau': "Château de Vizille", 'mesage': "Notre-Dame-de-Mésage", 'vaulnaveys': "Vaulnaveys-le-Haut", 'paillet': "Mas du Paillet", 'premol': "Chartreuse de Prémol",
 'sechilienne': "Séchilienne", 'jarrie': "Jarrie", 'laffrey': "Laffrey", 'lac': "Grand lac de Laffrey", 'bergogne': "La Bergogne", 'villard': "Le Villard-Saint-Christophe", 'stjean': "Saint-Jean-de-Vaulx",
 'lamure': "La Mure", 'grenoble': "Grenoble", 'brocherie': "Rue Brocherie", 'eybens': "Eybens", 'livet': "Livet", 'bourg': "Le Bourg-d'Oisans", 'lautaret': "Col du Lautaret", 'briancon': "Briançon",
 'f-paris': "Paris", 'f-vinay': "Vinay", 'f-vizille': "Vizille", 'f-grenoble': "Grenoble", 'f-beaucaire': "Beaucaire", 'f-lyon': "Lyon", 'f-trevoux': "Trévoux", 'f-macon': "Mâcon", 'f-chalon': "Chalon-sur-Saône",
 'f-sens': "Sens", 'f-digne': "Digne", 'f-allos': "Allos", 'f-bourgogne': "La Bourgogne", 'f-strasbourg': "Strasbourg", 'f-nancy': "Nancy", 'f-amiens': "Amiens", 'f-abbeville': "Abbeville", 'f-montreuil': "Montreuil",
 'f-boulogne': "Boulogne-sur-Mer", 'f-calais': "Calais", 'f-stomer': "Saint-Omer", 'f-valenciennes': "Valenciennes", 'f-givet': "Givet", 'f-luxembourg': "Luxembourg", 'f-treves': "Trèves", 'f-mayence': "Mayence",
 'e-vizille': "Vizille", 'e-lyon': "Lyon", 'e-chalon': "Chalon-sur-Saône", 'e-paris': "Paris", 'e-boulogne': "Boulogne-sur-Mer", 'e-mayence': "Mayence", 'e-francfort': "Francfort", 'e-marbourg': "Marbourg", 'e-cassel': "Cassel",
 'e-halberstadt': "Halberstadt", 'e-magdebourg': "Magdebourg", 'e-berlin': "Berlin", 'e-thorn': "Thorn", 'e-varsovie': "Varsovie",
 'p-messageries': "Les Messageries", 'p-theatre': "Théâtre-Français", 'p-fosses': "Rue des Fossés-Monsieur-le-Prince", 'p-luxembourg': "Palais du Luxembourg", 'p-ecole': "École de médecine",
 'p-hoteldieu': "Hôtel-Dieu", 'p-notredame': "Notre-Dame",
 'b-hopital': "L'hôpital", 'b-haute': "Ville haute", 'b-port': "Le port", 'b-camp': "Le camp", 'b-flotte': "Au large, la flotte anglaise", 'b-route': "Route de Pont-de-Briques",
 'v-hopital': "Hôpital de l'Enfant-Jésus", 'v-saxe': "Palais de Saxe", 'v-chateau': "Château royal", 'v-praga': "Praga", 'v-vistule': "La Vistule", 'v-wola': "Route de Wola", 'v-faubourg': "Faubourg de Cracovie",
}

# ---- Les périodes, calées sur les chapitres du livre
PERIODES = [
 dict(id='enfance', court='Enfance', titre=['Une enfance', 'à Vizille'], dates="1786-1800", episodes=['episode-1', 'episode-2', 'episode-3', 'episode-4'],
   texte="Les ancêtres, la naissance puis la Révolution, jusqu'à la mort du père.",
   carte=dict(l='vizille vaulnaveys premol bergogne', z=-.4)),
 dict(id='etudes', court='Études', titre=['Apprenti, écolier,', 'étudiant'], dates="1800-1806", episodes=['episode-5', 'episode-6', 'episode-7', 'episode-8', 'episode-9'],
   texte="De la manufacture du château à l'École de médecine, en passant par Séchilienne et Grenoble.",
   carte=dict(l='f-paris f-grenoble f-lyon f-chalon', r='grenoble-lyon lyon-chalon chalon-paris', z=-.4)),
 dict(id='armee', court='Grande Armée', titre=['Chirurgien de la', 'Grande Armée'], dates="1806-1808", episodes=['episode-10', 'episode-11', 'episode-12'],
   texte="Boulogne sous les bombes, la route de Pologne et les nuits de Varsovie.",
   carte=dict(l='e-varsovie e-mayence e-berlin e-thorn', r='mayence-francfort francfort-cassel cassel-berlin berlin-thorn thorn-varsovie', z=-1)),
]
# toute sa route, sur la carte de 1811
VOYAGE = dict(l='e-vizille e-paris e-boulogne e-mayence e-berlin e-varsovie', r='e-vizille-paris e-paris-boulogne e-boulogne-mayence mayence-francfort francfort-cassel cassel-berlin berlin-thorn thorn-varsovie', z=-1)
# La carte complète : pour chaque carte, ce qui est affiché et les objets des épisodes, épinglés avec un décalage en pixels
VUES = {
 'europe': (dict(VOYAGE, l='e-paris e-boulogne e-mayence e-berlin e-varsovie', c='e-vizille', nu=1), [('vizille', 'e-vizille', 0, 0), ('episode-8', 'e-chalon', 74, -14), ('episode-10', 'e-boulogne', 0, 0), ('episode-11', 'e-thorn', -40, -34), ('episode-12', 'e-varsovie', -58, 128)]),
 'dauphine': (dict(l='vizille', c='grenoble lac premol sechilienne mesage'), [('prologue', 'mesage', -92, 34), ('episode-1', 'vaulnaveys', 0, 0), ('episode-2', 'vizille', -10, -20), ('episode-3', 'lac', 38, 0), ('episode-4', 'premol', 0, 0),
   ('episode-5', 'chateau', -46, 120), ('episode-6', 'sechilienne', 64, 30), ('episode-7', 'grenoble', 0, 0), ('episode-9', 'eybens', 0, 0)]),
 'france': (dict(l='f-paris f-vizille f-lyon f-strasbourg f-mayence f-boulogne', r='grenoble-vizille grenoble-lyon lyon-chalon chalon-paris', p='strasbourg-paris paris-boulogne boulogne-mayence', nu=1), [('episode-8', 'f-chalon', 76, -16), ('episode-10', 'f-amiens', -96, 6), ('episode-11', 'f-givet', 0, 0)]),
 'paris': (dict(l='p-fosses p-theatre p-messageries p-luxembourg p-ecole p-hoteldieu p-notredame', z=-.4, nu=1), [('episode-8', 'p-theatre', -110, -20), ('episode-10', 'p-hoteldieu', 90, -70)]),
 'boulogne': (dict(l='b-hopital b-haute b-port b-camp b-flotte b-route', z=-1, nu=1), [('episode-10', 'b-hopital', -20, -24)]),
 'varsovie': (dict(l='v-hopital v-saxe v-chateau v-praga v-wola', c='v-vistule', z=-.8, nu=1), [('episode-12', 'v-vistule', 0, 0)]),
}

VERS_PARIS = 'grenoble-lyon lyon-chalon chalon-paris'
# ---- Les parcours guidés : (épisode, date, titre, texte, lieux, réglages)
PARCOURS = {
 'enfance': [
  ('episode-1', "1625", "La lettre d'un soldat", "Jacques Bonnardon, en garnison à Paris, annonce à sa sœur de Vinay qu'il a obtenu une place de garde dans le mandement de Vizille. Il s'y marie en 1628.",
   'f-vizille f-paris f-vinay', dict(r='-chalon-paris -lyon-chalon -grenoble-lyon grenoble-vizille')),
  ('episode-1', "1778", "La foire de Beaucaire", "Enrichi par le commerce du chanvre, le grand-père de Basile écrit de Beaucaire à sa femme : qu'elle achète la plus belle propriété du pays.",
   'f-beaucaire f-vizille', dict(r='vizille-beaucaire')),
  ('episode-1', "1778", "Le domaine de Saint-Georges", "Ce sera Saint-Georges, à Vaulnaveys. Les trois fils du marchand de chanvre fondent chacun une branche de la famille.",
   'vaulnaveys=Vaulnaveys,_domaine_de_Saint-Georges vizille', dict(z=-.4)),
  ('episode-2', "28 juillet 1786", "La naissance de Basile Bonnardon", "Il est le septième enfant d'Anne Chaffoin et du chirurgien Pierre Bonnardon.", 'vizille', dict(z=0)),
  ('episode-2', "29 juillet 1786", "La marraine de Prémol", "La supérieure des Chartreusines est la marraine de l'enfant. Quand la Révolution fermera le couvent, Pierre Bonnardon abritera religieux et religieuses dans sa propriété de Vaulnaveys.",
   'premol vaulnaveys vizille', dict(z=-.4)),
  ('episode-3', "21 juillet 1788", "L'assemblée de Vizille", "Les représentants du Dauphiné se réunissent au château. Basile va avoir deux ans.", 'chateau', dict(z=.6)),
  ('episode-3', "Vers 1790", "Le hameau de Marion", "La variole le défigure à quatre ans. Il est confié à Marion, une servante née à la Bergogne, au bord du grand lac de Laffrey.", 'bergogne lac', dict(z=0)),
  ('episode-3', "Sous la Révolution", "Le pain du mas du Paillet", "La famille connaît la gêne. M. Boujart, riche fermier de Vaulnaveys-le-Bas, lui apporte du pain et quelques denrées.", 'paillet vizille', dict(z=-.2)),
  ('episode-4', "Avant 1800", "Douze heures de marche", "Pierre Bonnardon raconte avoir fait le trajet de Briançon à Vizille en douze heures, soit près de cent kilomètres par la route du Lautaret.",
   'vizille briancon lautaret bourg', dict(r='briancon-vizille', z=-1)),
  ('episode-4', "Août 1800", "La dernière nuit du père", "Il annonce l'heure de sa mort et garde près de lui son fils de quatorze ans, à qui il remet sa montre en argent.", 'vizille', dict(z=.3)),
 ],
 'etudes': [
  ('episode-5', "Vers 1800", "La manufacture du château", "Apprenti graveur sur bois dans une fabrique de toiles peintes, Basile sert surtout de garçon de courses.", 'chateau=La_manufacture_du_château', dict(z=.6)),
  ('episode-6', "Vers 1800", "La pension du curé Perrachon", "À Séchilienne, il traverse le cimetière la nuit pour rejoindre la fille du fermier du château. Le curé finit par le renvoyer.", 'sechilienne vizille', dict(r='vizille-sechilienne', z=-.3)),
  ('episode-7', "Vers 1801", "La plus haute tour de Grenoble", "Il loge rue Brocherie, chez le pharmacien Liotard, dans une chambre garnie d'un baromètre et de plusieurs lunettes.", 'grenoble sechilienne', dict(r='sechilienne-grenoble')),
  ('episode-9', "1802", "Simon Honnorat, d'Allos", "Basile se lie à Grenoble avec cet étudiant qui lit le grec, le latin et l'italien. La mère de Basile lui confie son fils pour le voyage de Paris.", 'f-allos f-digne f-grenoble', dict(z=0)),
  ('episode-9', "Novembre 1802", "Les adieux d'Eybens", "Colin, l'homme de confiance de la maison, accompagne Basile jusqu'ici et pas plus loin : au-delà, une barrière fait payer 25 centimes. Il lui remet un gros paquet ficelé.", 'eybens vizille grenoble', dict(r='vizille-eybens')),
  ('episode-8', "Novembre 1802", "La diligence de Lyon", "La voiture roule deux jours et deux nuits depuis Grenoble. Une journée de repos suit l'arrivée.", 'f-lyon f-grenoble', dict(r='grenoble-lyon', z=.4)),
  ('episode-8', "Novembre 1802", "Le coche de la Saône", "Des chevaux tirent ce grand bateau ponté jusqu'à Chalon, en deux jours. La première halte est à Trévoux pour le dîner, la seconde à Mâcon, le soir.", 'f-macon f-trevoux f-chalon f-lyon', dict(r='lyon-chalon', p='grenoble-lyon', z=.4)),
  ('episode-8', "Novembre 1802", "La cathédrale de Sens", "La diligence de Bourgogne prend le relais. Basile, que Lyon n'a guère impressionné, s'émeut enfin devant ce monument.", 'f-sens f-paris f-chalon', dict(r='chalon-paris', p='grenoble-lyon lyon-chalon')),
  ('episode-8', "Novembre 1802", "Une soirée au théâtre", "Un guide conduit les deux amis au Théâtre-Français. Au retour, seuls, ils errent près de deux heures dans Paris.", 'p-theatre p-messageries', dict(z=.2)),
  ('episode-8', "De 1802 à 1805", "La chambre des étudiants", "Ils logent rue des Fossés-Monsieur-le-Prince, entre le Luxembourg et l'École de médecine.", 'p-fosses p-luxembourg p-ecole', dict(z=.4)),
  ('episode-10', "2 décembre 1804", "Le cortège du sacre", "Depuis l'entrée de l'Hôtel-Dieu, l'étudiant regarde passer Napoléon, qui se rend à Notre-Dame.", 'p-hoteldieu p-notredame', dict(z=.3)),
 ],
 'armee': [
  ('episode-10', "Été 1806", "De Strasbourg à Boulogne", "Devenu chirurgien militaire, il fait la route à pied, par étapes. Il lui faut dix jours pour gagner Paris, où il tente en vain de démissionner.", 'f-boulogne f-strasbourg f-paris f-amiens', dict(r='strasbourg-paris paris-boulogne')),
  ('episode-10', "Été 1806", "La mer, enfin", "Il n'avait jamais vu la mer. Des hauteurs de Pont-de-Briques, il aperçoit le port pavoisé, le camp et la flotte anglaise.", 'b-port b-camp b-flotte b-route', dict(z=-1)),
  ('episode-10', "8 octobre 1806, minuit", "Une bombe dans la cour", "Elle s'enfonce dans la terre meuble, tout près du chirurgien de garde, mais n'éclate pas. Le plan est anglais : il fut publié à Londres deux ans plus tôt.", 'b-hopital b-flotte', dict(z=-.8)),
  ('episode-11', "Mars 1807", "À pied jusqu'à Mayence", "Avec un chirurgien de marine, il longe les places fortes du Nord puis traverse les Ardennes, souvent sous la pluie.",
   'f-mayence f-boulogne ~f-stomer f-valenciennes ~f-givet f-luxembourg ~f-treves', dict(r='boulogne-mayence')),
  ('episode-11', "Mars 1807", "La colonne de Mayence", "Trois mille hommes et deux canons partent pour la Pologne. À Francfort, Basile s'offre un nécessaire de campagne.", 'e-francfort e-mayence', dict(r='mayence-francfort', z=0)),
  ('episode-11', "Printemps 1807", "Deux Vizillois à Cassel", "Amboise et Chaléon, conscrits de la colonne, ont partagé la voiture et la table de leur compatriote jusqu'à cette ville.", 'e-cassel e-francfort', dict(r='francfort-cassel', p='mayence-francfort', z=-.2)),
  ('episode-11', "Printemps 1807", "Berlin sans son char", "La porte de Brandebourg a perdu son attelage de quatre chevaux, emporté à Paris par les Français. Basile s'arrête deux jours dans la capitale prussienne.", 'e-berlin e-cassel', dict(r='cassel-berlin', p='mayence-francfort francfort-cassel')),
  ('episode-11', "Printemps 1807", "Le quartier général de Thorn", "Malade, Basile est séparé de ses camarades, qui partent pour l'avant-garde. Lui est envoyé à Varsovie.", 'e-thorn e-berlin', dict(r='berlin-thorn', p='francfort-cassel cassel-berlin')),
  ('episode-11', "Printemps 1807", "Douze jours de neige", "Dans ce pays ravagé par la guerre, les jeunes chirurgiens passent huit jours sans un morceau de pain.", 'e-varsovie e-thorn', dict(r='thorn-varsovie', p='cassel-berlin berlin-thorn', z=0)),
  ('episode-12', "1807", "L'hôpital de l'Enfant-Jésus", "Six cents malades attendent le nouveau chef de service. Le plan de 1772 désigne cet hôpital par son autre nom, les Enfants trouvés.", 'v-hopital', dict(c='v-saxe', z=.2)),
  ('episode-12', "Hiver 1807-1808", "Les traîneaux de la Vistule", "Par 27 degrés au-dessous de zéro, les familles nobles offrent aux Français des promenades au galop, à la lueur des torches.", 'v-vistule v-praga', dict(c='v-hopital', z=-.8)),
 ],
}
