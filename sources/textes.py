# Textes du feuilleton (un bloc par épisode). Balises : "## " intertitre, "- " élément de liste, "[[nom]]" image.
CC = ' <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.fr">CC BY-SA 4.0</a>, recadrée'
IMAGES = {
 'mesage': ("Église romane de Notre-Dame-de-Mésage.", 'Photographie de <a href="https://commons.wikimedia.org/wiki/File:ND-M%C3%A9sage-St-Firmin-%C3%A9glise.JPG">DoucF</a>, 2013,' + CC, '', 1100, 742),
 'laffrey': ("Le grand lac de Laffrey.", 'Photographie de <a href="https://commons.wikimedia.org/wiki/File:Grand_Lac_de_Laffrey_depuis_le_sud_en_juin_2019.jpg">Jean-Paul Corlin</a>, 2019,' + CC, '', 1211, 760),
 'chateau-2026': ("Le château de Vizille en novembre 2026.", 'Photographie d’<a href="https://commons.wikimedia.org/wiki/File:Ch%C3%A2teau_de_Vizille_et_mus%C3%A9e_de_la_R%C3%A9volution_fran%C3%A7aise,_depuis_le_sud-est,_Vizille,_2026.jpg">Antimuonium</a>,' + CC, '', 940, 450),
 'chateau-duchemin': ("Un pavillon du château de Vizille, avant 1914.", 'Photographie d’Émile Duchemin. Source <a href="https://gallica.bnf.fr/ark:/12148/btv1b106678588">gallica.bnf.fr</a> / Bibliothèque nationale de France', 'encre', 1040, 806),
 'brocherie': ("La rue Brocherie aujourd'hui.", 'Photographie de <a href="https://commons.wikimedia.org/wiki/File:Rue_Brocherie.jpg">JPC38</a>, 2021,' + CC, '', 718, 660),
 'boilly-1803': ("L'arrivée d'une diligence à Paris, dans la cour des Messageries.", "Tableau de Louis-Léopold Boilly, 1803, musée du Louvre", '', 1196, 684),
 'table-1615': ("Une table bien garnie, d'où vient le pain de l'affiche.", "Floris van Dijck, « Nature morte aux fromages », vers 1615, Rijksmuseum, Amsterdam", '', 1200, 888),
 'fusees-1827': ("Tir de fusées à la Congreve depuis des chaloupes.", "Planche de William Congreve, Londres, 1827", '', 1164, 576),
 'lafontaine-1797': ("Le docteur Lafontaine en habit bleu et la dame au ruban rose, sans doute son épouse, en 1797.", "Kazimierz Wojniakowski, « Réunion dans un parc », détail, musée national de Varsovie", '', 1200, 1015),
 'varsovie-1804': ("Varsovie en 1804. Au loin, un pont de bateaux traverse la Vistule. Imprimée en négatif, cette vue d'été est devenue la nuit d'hiver de l'affiche.", "Aquarelle de Zygmunt Vogel, musée national de Varsovie", '', 1200, 869),
}

EPISODES = [
 dict(id='prologue', rang='Prologue', titre='Printemps 1975', date='15 novembre 2026',
  resume="Un journal brûlé, un récit réécrit de mémoire et une visite inattendue dans une vieille ferme de Notre-Dame-de-Mésage.",
  quand='Printemps 1975', ou='Notre-Dame-de-Mésage', avec_='Pierre et Anne-Marie Causse, Robert Aillaud', lieux=['Notre-Dame-de-Mésage'],
  texte="""Un couple de retraités frappe à la porte d'une vieille ferme de Notre-Dame-de-Mésage. Ils cherchent la maison où leur ancêtre, un médecin vizillois, s'est marié en 1812.
L'homme qui leur ouvre, Robert Aillaud, futur cofondateur des Amis de l'Histoire du Pays Vizillois, habite justement la ferme où a été servi le repas de noces.
Ces visiteurs, Pierre et Anne-Marie Causse, détiennent un trésor : les souvenirs de cet ancêtre, qu'ils sont en train de recopier à la machine. Leur copie comptera 270 pages.
[[mesage]]
Le journal d'origine a brûlé en 1825 dans l'incendie de Vizille. Le manuscrit réécrit de mémoire à partir de 1852 a été rendu à un lointain cousin et Robert Aillaud ne le verra jamais. Le livre repose sur la copie.
Pierre Causse refusera toujours de la publier : il juge la vie militaire de son aïeul « bien trop dépravée ». En 2008, sa veuve de 95 ans glisse à Robert Aillaud : « Après deux siècles, il y a prescription. »
## Ce que racontent ces pages
Un pensionnaire de quinze ans traverse de nuit le cimetière de Séchilienne, sous les chauves-souris, pour rejoindre une bergère. Un jeune chirurgien suit la Grande Armée d'Essling à Wagram. Un premier adjoint au maire voit Napoléon traverser Vizille le chapeau à la main puis, dix ans plus tard, une pluie de feu s'abattre sur le bourg, pareille à de la neige.
Ces trois hommes n'en font qu'un : Basile Bonnardon.
Avec lui, ce feuilleton vous emmènera de village en village : de Jarrie à Livet-et-Gavet, de Laffrey à Vaulnaveys, en passant par Notre-Dame-de-Mésage, Séchilienne ou Saint-Jean-de-Vaulx.""",
  suite="L'histoire des Bonnardon à Vizille s'ouvre en 1625, avec la lettre d'un soldat à sa sœur."),

 dict(id='episode-1', rang='Épisode 1', titre='Les origines de la famille', date='16 novembre 2026',
  resume="D'un soldat du régiment d'Aunis à un marchand de chanvre, comment les Bonnardon se sont établis à Vizille.",
  quand='De 1625 à 1778', ou='Vizille, Vaulnaveys', avec_='Jacques Bonnardon et ses trois fils', lieux=['Vizille','Vaulnaveys'],
  texte="""Tout commence par une lettre. En 1625, un certain Jacques Bonnardon, soldat du régiment d'Aunis en garnison à Paris, écrit à sa sœur, rentière à Vinay : il vient d'obtenir son congé et une place de garde général des propriétés que le duc d'Orléans possède, selon Basile, dans le mandement de Vizille. Il s'y installe aussitôt et s'y marie en 1628. Basile avait retrouvé cette lettre dans les papiers de famille ; elle a malheureusement disparu dans l'incendie de sa maison en 1825.
Son fils, tailleur d'habits, est aussi garde au château. Son petit-fils, Jacques, né en 1712, devient chirurgien et ajoute à son métier un commerce de chanvre qui fait travailler trente à quarante ouvriers. Le voilà parmi les hommes les plus aisés du pays.
Consul de Vizille, il porte le dais à la procession de la Fête-Dieu et choisit pour l'accompagner ses trois fils, richement vêtus. En 1778, depuis la foire de Beaucaire où il a fait de brillantes affaires, il écrit à sa femme d'acheter « la plus belle propriété qu'elle pourrait trouver dans le pays ». Ce sera le domaine de Saint-Georges, à Vaulnaveys.
## Trois fils, trois branches
Chacun fonde l'une des grandes lignées de la famille. L'aîné, surnommé « le Dose », est batailleur et amateur de bonne chère. Pierre, dit « le Briançonnais », chirurgien, est le père de Basile. François, dit « le Magistrat », maire de Vizille, est si fort qu'il soulève des poids énormes avec ses dents.
Basile gardait précieusement le congé militaire de ce grand-père, collé sur le panneau d'un vieux garde-manger sauvé des flammes. Il posait alors cette question à ses enfants : « C'est un souvenir de famille, le conservera-t-on ? »""",
  suite="Le Dose, le Briançonnais, le Magistrat : Basile consacre de longues pages à ces trois caractères bien trempés et à leurs descendants. Le feuilleton passe directement à sa propre naissance."),

 dict(id='episode-2', rang='Épisode 2', titre='La naissance de Basile Bonnardon', date='17 novembre 2026',
  resume="Un septième enfant, des parrains de haut rang et un prénom absent de l'acte de naissance.",
  quand='28 juillet 1786', ou='Vizille, chartreuse de Prémol', avec_='Anne Chaffoin et Pierre Bonnardon', lieux=['Vizille','Vaulnaveys'],
  texte="""Vizille, 28 juillet 1786. Anne Chaffoin, épouse de Pierre Bonnardon, dit « le Briançonnais », met au monde son septième enfant après quatre jours de souffrances. Plusieurs de ses aînés sont nés au Villard-Saint-Christophe ou à Vaulnaveys-le-Haut ; lui voit le jour à Vizille, dans la maison familiale. Ce sera le dernier de la famille : Antoine Basile.
## Des parrains de haut rang
Le lendemain, l'enfant est porté au baptême par son frère aîné et sa cousine Magdeleine, deux enfants eux-mêmes. Ils ne sont pourtant que des remplaçants. Les véritables parrain et marraine sont le grand vicaire et la supérieure des Chartreusines de Prémol, couvent dont Pierre Bonnardon est le médecin très apprécié.
Quand la Révolution ferme le couvent, il prend des risques : religieux et religieuses trouvent refuge dans sa propriété de Vaulnaveys pendant plus de six semaines.
Des années plus tard, les deux grands personnages viennent rendre visite à leur filleul. L'un vit à Lyon, l'autre en Bourgogne ; tous deux appartiennent à de très grandes familles. Basile écrira : « Je crois que sans les évènements politiques qui firent supprimer les couvents, j'aurais obtenu de grandes faveurs de ces parrains. »
## Basile ou Hélie
Dans son entourage, Basile est aussi appelé Hélie. Il ajoutera même ce prénom sur son diplôme de docteur en médecine, avant de constater qu'il ne figure pas sur son acte de naissance.""",
  suite="À quatre ans, Basile tombe si gravement malade que sa famille désespère de le sauver. Il est confié à Marion, une servante venue des bords du lac de Laffrey."),

 dict(id='episode-3', rang='Épisode 3', titre='Une enfance sous la Révolution', date='21 novembre 2026',
  resume="Défiguré par la variole à quatre ans, l'enfant grandit dans un Vizille bouleversé par la Révolution.",
  quand='De 1788 à 1793', ou='Vizille, Saint-Théoffrey, Vaulnaveys-le-Bas', avec_='Marion, Pierre Bonnardon, M. Boujart', lieux=['Laffrey','Vizille','Vaulnaveys'],
  texte="""Jusqu'à l'âge de quatre ans, Basile est, à ce qu'il entendra dire plus tard, un très bel enfant. Puis la petite vérole (la variole) le frappe. Elle le défigure complètement et la maladie devient si grave que sa famille perd l'espoir de le sauver.
L'enfant est laissé aux soins d'une domestique qui s'est attachée à lui : Marion. Née au hameau de la Bergogne, à Saint-Théoffrey, au bord du grand lac de Laffrey, elle lui parle souvent de son village.
[[laffrey]]
L'enfant survit. Mariée et mère de famille, Marion lui garde toute sa vie la même affection. Elle meurt peu après le retour de Basile de ses campagnes. Il écrira : « Je regrette bien de n'avoir pu ni à elle ni à sa famille donner un témoignage de ma reconnaissance. »
## Vizille au cœur de la Révolution
Basile va avoir deux ans lorsque, le 21 juillet 1788, les représentants du Dauphiné se réunissent au château de Vizille.
Son père, Pierre Bonnardon, accueille la Révolution avec enthousiasme : capitaine des grenadiers de la garde nationale de Vizille, il conserve chez lui le drapeau du bataillon. Lorsque le roi est déchu, il démissionne de tous ses emplois. Il cache pendant plusieurs jours un colonel noble en fuite, alors que la loi punit de mort quiconque héberge un proscrit.
[[chateau-2026]]
La famille connaît alors la gêne, parfois même la misère. Il lui arrive de n'avoir pour toute nourriture que le pain et les quelques denrées apportés par un ami, M. Boujart, riche fermier du mas du Paillet à Vaulnaveys-le-Bas.
En 1793, l'hospice de Vizille est détruit. Sa chapelle, dont l'enfant se rappellera la niche garnie de coquillages près du bénitier, devient le siège de la société populaire. Basile écrira : « Je ne rappelle jamais à ma mémoire sans un sentiment d'effroi, les jours néfastes de mes premières années. »""",
  suite="Août 1800. Le père de Basile ne peut plus s'allonger. Il passe ses nuits dans un étonnant fauteuil que les Chartreusines de Prémol ont fait construire pour lui. Une nuit, il demande à son fils de rester près de lui."),

 dict(id='episode-4', rang='Épisode 4', titre='La dernière nuit du père', date='24 novembre 2026',
  resume="Août 1800. Pierre Bonnardon annonce l'heure de sa mort et garde son fils près de lui.",
  quand='Août 1800', ou='Vizille', avec_='Pierre Bonnardon, dit « le Briançonnais »', lieux=['Vizille'],
  texte="""Pierre Bonnardon soigne sa mise et ses mains. Il ne parle que le français, même à ses domestiques. Marcheur infatigable, il raconte avoir fait le trajet de Briançon à Vizille en douze heures, par des chemins de montagne souvent couverts de neige. Basile précise que son père ne mentait jamais.
## Le fauteuil des Chartreusines
Depuis longtemps, un asthme compliqué d'une hydropisie de poitrine l'empêche de s'allonger. Il passe ses nuits près du feu, dans son petit salon, assis dans un fauteuil que les Chartreusines de Prémol ont fait construire pour lui. C'est un véritable chef-d'œuvre : roulettes, écrans, coussins, abat-jour, petite table pour écrire et manger. Des ressorts permettent au malade de le déplacer, de l'incliner ou de le redresser sans l'aide de personne.
## Les dernières recommandations
Il annonce l'heure de sa mort à quelques minutes près. Le dernier soir, il envoie son épouse se coucher et garde près de lui Basile, qui a quatorze ans. Il ne lui reste, dit-il, que quelques instants à vivre. Il regrette l'absence de son fils aîné, à qui il aurait voulu dire les mêmes choses. Viennent alors les recommandations :
- être toujours sage ;
- respecter sa mère et lui obéir ;
- fuir les mauvaises compagnies ;
- ne jamais mentir ;
- rester d'une probité sans tache ;
- apprendre un métier pour vivre honorablement et aider sa mère ;
- aimer son frère ;
- ne jamais laisser la justice se mêler des affaires de famille.
Puis il lui remet sa montre en argent, les boucles de ses souliers, ses jarretières d'argent, une timbale et un gobelet. Il renvoie ensuite l'enfant se coucher.
Pierre Bonnardon meurt dans la nuit, comme il l'avait prévu. Son épouse et son fils, couchés près de lui, n'entendent pas le moindre gémissement.
Le fauteuil des Chartreusines disparaîtra en 1825 dans l'incendie de la maison de Basile. Il écrira l'avoir beaucoup regretté.""",
  suite="Basile devient apprenti graveur sur bois à la manufacture de toiles peintes installée dans le château de Vizille. Un jour, il est envoyé chez les menuisiers réclamer de la « peau de chien ». Sa carrière de graveur ne s'en remettra pas."),

 dict(id='episode-5', rang='Épisode 5', titre="L'apprenti graveur", date='28 novembre 2026',
  resume="À la manufacture du château, l'apprenti est envoyé réclamer de la « peau de chien » chez les menuisiers. Mal lui en prend.",
  quand='À quatorze ans', ou='Château de Vizille', avec_='MM. Arnold et Dubois, le cousin Jacques', lieux=['Vizille'],
  texte="""À quatorze ans, après la mort de son père, Basile doit apprendre un métier (« me donner un état », écrit-il). Sa mère le place, sur les conseils du cousin Jacques, comme apprenti graveur sur bois à la manufacture de toiles peintes de MM. Arnold et Dubois, installée au château de Vizille. Les graveurs taillent les planches qui servent à imprimer les motifs sur les toiles.
## Le souffre-douleur de l'atelier
Le frère cadet d'un des associés, qui déteste le cousin Jacques, se venge sur Basile. Vingt fois par jour, il le détourne de son travail pour diverses corvées : tourner la meule, rapporter de l'eau, porter des billets à des jeunes filles ou faire des courses chez les menuisiers.
Basile n'apprend rien et devient le souffre-douleur de l'atelier. Il supplie sa mère de le retirer, en vain.
## La « peau de chien »
Un jour, l'Arnold cadet l'envoie chez les menuisiers demander de la « peau de chien ». Le mot désigne en réalité le cuir rugueux d'un petit squale, employé pour polir le bois.
Le chef menuisier, un vieillard irascible, prend la demande pour une insolence et lui administre une volée de coups de règle. Basile en garde les marques plusieurs jours et le souvenir plus d'un demi-siècle.
Il ne retournera jamais à l'atelier : « Ainsi finit ma vie de graveur sur bois. »
[[chateau-duchemin]]""",
  suite="Au Villard-Saint-Christophe, M. Pommier, juge de paix du canton de La Mure et ami de la famille, envisage de marier Basile à l'une de ses filles, à condition qu'il étudie la médecine. Le voici pensionnaire chez le curé Perrachon, à Séchilienne."),

 dict(id='episode-6', rang='Épisode 6', titre='Les nuits de Séchilienne', date='4 décembre 2026',
  resume="Pour rejoindre la fille du fermier, il faut traverser le cimetière, la nuit, parmi les chauves-souris.",
  quand='À quatorze et quinze ans', ou='Séchilienne', avec_='Le curé Perrachon', lieux=['Séchilienne'],
  texte="""Juge de paix à La Mure et ami de la famille, M. Pommier propose un marché à la mère de Basile : il lui donnera l'une de ses filles, à condition qu'il étudie la médecine. Basile, quatorze ans, entre donc en pension chez M. Perrachon, curé de Séchilienne. Il sait à peine lire et écrire.
Son frère aîné vient souvent le voir et l'entraîne au cabaret. Au cours de ces sorties, Basile fait la connaissance de la fille du fermier du château, qui lui donne rendez-vous aux veillées du soir dans l'écurie de son père.
## La traversée du cimetière
Reste à sortir la nuit. Avec son camarade de lit, il dévisse la serrure du dortoir et musèle le chien de garde. Mais la cure est bâtie au milieu du cimetière, à côté des ruines de l'ancien hôpital des lépreux, peuplées de hiboux et de milliers de chauves-souris. Seul parmi les tombes, couvert d'une sueur froide, Basile s'élance dans la nuit noire.
Plus d'un demi-siècle plus tard, il écrit encore : « Il me semble que mes cheveux se dressent sur ma tête à ce souvenir. »
La peur s'émousse avec le temps, mais le curé finit par découvrir les absences de son élève et le renvoie. Basile regrettera toute sa vie ces études interrompues.""",
  suite="À Grenoble, Basile loge au sommet de la plus haute tour de la ville, chez un pharmacien qui fabrique l'élixir des Chartreux. Sa chambre est équipée d'une lunette d'approche, dont l'usage ne sera pas toujours scientifique."),

 dict(id='episode-7', rang='Épisode 7', titre='La tour de la rue Brocherie', date='9 décembre 2026',
  resume="À Grenoble, une chambre au sommet de la plus haute tour de la ville, chez le pharmacien de l'élixir des Chartreux.",
  quand='Vers 1801', ou='Grenoble, rue Brocherie', avec_='M. Liotard et M. Silvy', lieux=['Grenoble'],
  texte="""Renvoyé de Séchilienne, Basile est placé par sa mère à Grenoble, chez un ami de son père : M. Liotard, pharmacien rue Brocherie et à l'hôpital militaire. Cet ancien frère lai de la chartreuse de Prémol, au-dessus de Vaulnaveys, y tenait la pharmacie du couvent. Il en a rapporté une copie de la recette de l'élixir des Chartreux, dont il fait un grand commerce.
Ce nom est connu des historiens de la liqueur de Chartreuse : après la Révolution, une copie du manuscrit de l'élixir est passée entre les mains d'un pharmacien grenoblois nommé Liotard. Basile, qui a vécu sous son toit, en apporte un témoignage de première main.
[[brocherie]]
## La chambre aux lunettes
M. Liotard aimerait former son pensionnaire pour qu'il parcoure le pays afin de vendre l'élixir. Basile n'y prend aucun goût. Il aime en revanche sa chambre : la maison possède alors la plus haute tour de Grenoble et le pharmacien a fait aménager à son sommet une pièce carrée à quatre fenêtres, garnie d'un baromètre, d'un thermomètre, d'une girouette reliée à un cadran et de plusieurs lunettes.
Le petit télescope ne sert pas seulement à observer le ciel. Basile le braque aussi sur les étages des maisons voisines, en particulier chez la jeune épouse d'un vieux marchand papetier, très soucieuse de sa toilette. De sa tour, il voyait, avoue-t-il, « de bien drôles de choses que j'aurais dû ne jamais voir ».
## Élève de M. Silvy
Au bout de huit mois, il obtient de quitter la pharmacie pour la médecine. Sa mère le place comme élève chez M. Silvy, l'un des médecins les plus réputés de Grenoble, surtout pour les accouchements. Basile l'accompagne à l'hospice et en ville, fait les pansements et suit aussi les cours de l'École centrale, où il décroche un second prix d'histoire naturelle. Brillant à l'oral, il reste faible à l'écrit, ce qui le fait échouer à d'autres concours.""",
  suite="Basile rencontre Simon Honnorat, futur médecin à Digne, savant aussi modeste que travailleur. Sa mère, conquise, lui confie son fils pour le voyage de Paris. Au moment du départ, l'homme de confiance de la maison tend au jeune homme un gros paquet soigneusement ficelé."),

 dict(id='episode-8', rang='Épisode 8', titre='Le voyage de Paris', date='16 décembre 2026',
  resume="Novembre 1802 : la diligence, le coche d'eau sur la Saône et une première soirée bien mouvementée.",
  quand='Novembre 1802', ou='De Grenoble à Paris', avec_='Simon Honnorat', lieux=['Paris','Grenoble'],
  texte="""Début novembre 1802, Basile quitte Grenoble avec Simon Honnorat. Il faut arriver à Paris avant la rentrée des cours, dans la seconde quinzaine du mois. La diligence met deux jours et deux nuits pour atteindre Lyon. Après une journée de repos, les voyageurs embarquent sur le coche de la Saône, un grand bateau ponté tiré par d'énormes chevaux. Les bateliers et leurs attelages marchent souvent dans l'eau, au point d'inquiéter les passagers.
À Trévoux puis à Mâcon, une nuée de jeunes filles attend au débarcadère pour entraîner les voyageurs vers leurs hôtels, ce qui amuse beaucoup le jeune homme. De Chalon-sur-Saône, la diligence de Bourgogne les conduit jusqu'à Paris.
[[boilly-1803]]
## Une France encore marquée par la Révolution
Les arbres de la liberté et leurs bonnets phrygiens ont presque tous disparu, les inscriptions révolutionnaires s'effacent des édifices publics, les routes sont mal entretenues mais sûres. Basile ne s'émeut vraiment qu'à Sens, devant la belle cathédrale en cours de restauration.
Pendant tout le trajet, Honnorat ne quitte pas son protégé d'une semelle. Il règle les dépenses et un seul regard un peu sévère suffit à corriger les envies du garçon.
## Première soirée à Paris
Le soir même de l'arrivée, Honnorat, grand amateur de spectacles, veut assister à une représentation au Théâtre-Français. Un guide leur fait payer six francs une course qui en aurait coûté un en voiture. Au retour, sans guide cette fois, ils s'égarent au milieu d'une foule de filles de joie. Honnorat, qui ne plaisante pas sur ce chapitre, joue des bras à droite et à gauche pour se dégager, Basile l'imite, les demoiselles crient au secours et les deux amis détalent.
Après près de deux heures d'errance, épuisés, ils entrent chez un marchand de vin ouvert la nuit. Le brave commerçant comprend vite, écrit Basile, « combien nous étions novices » et leur prête un garçon de comptoir pour les reconduire à leur hôtel, distant de plusieurs kilomètres.
Deux jours plus tard, les voilà installés dans une chambre garnie de la rue des Fossés-Monsieur-le-Prince, près du Luxembourg et de l'École de médecine. Les études peuvent commencer.""",
  suite="Avant les études de médecine, un retour en arrière s'impose : que contenait donc le gros paquet remis à Basile au moment du départ ?"),

 dict(id='episode-9', rang='Épisode 9', titre='Le paquet de Colin', date='23 décembre 2026',
  resume="Retour sur le départ pour Paris et sur ce qu'une mère prévoyante avait glissé dans un gros paquet ficelé.",
  quand='Novembre 1802', ou='Vizille, Eybens', avec_='Sa mère, Colin, Simon Honnorat', lieux=['Vizille','Eybens'],
  texte="""À la fin de l'épisode 7, l'homme de confiance de la maison tendait à Basile un gros paquet soigneusement ficelé. Voici d'où il venait et ce qu'il contenait.
Tout part d'une rencontre. À Grenoble, Basile se lie avec Simon Honnorat, futur médecin à Digne. Né à Allos, dans les Basses-Alpes, élevé par un oncle curé qui avait quitté son ministère pour l'instruire, il lit le grec, le latin et l'italien. Marié jeune pour échapper au service militaire, déjà père de trois enfants, il a laissé sa famille pour étudier la médecine et les sciences naturelles. Basile lui vouera toute sa vie une admiration sans réserve : « C'était l'homme le plus laborieux et le plus vertueux que j'ai jamais connu. »
La mère de Basile, enchantée de cette amitié, apprend qu'Honnorat part pour Paris. Elle le prie aussitôt d'emmener son fils. Basile n'a que seize ans. Il reconnaîtra plus tard qu'il était bien risqué d'envoyer un garçon de cet âge, la bourse bien garnie, dans le Paris de l'époque.
## La dinde du repas d'adieu
Avant le départ, la mère réunit quelques amis autour d'une dinde rôtie qu'elle a élevée elle-même. Une bonne part est mise de côté, sans que Basile sache pour qui.
Le jour venu, Colin, ancien cocher devenu l'homme de confiance de la maison, accompagne Basile jusqu'à Eybens, d'où il doit ramener le cheval. Pas plus loin : au-delà, une barrière fait payer 25 centimes pour l'entretien des routes et la mère tient à cette économie. Au moment de la séparation, Colin sort de sa poche le gros paquet qu'il avait ordre de remettre au voyageur. C'est le morceau de dinde, pour que Basile ne manque pas d'un bon repas en chemin.
## Le cadeau à Colin
Basile s'en amuse. La même mère lui a rempli la poche de pièces d'or de 48 francs, de quoi s'offrir une volaille en route si l'envie l'en prenait. Il lui faut presque employer la force pour que Colin accepte de garder le cadeau et de le partager avec sa famille.""",
  suite="Trois années d'études attendent Basile à Paris. Il en sortira chirurgien militaire."),

 dict(id='episode-10', rang='Épisode 10', titre='Le baptême du feu', date='22 décembre 2026',
  resume="À Boulogne-sur-Mer, une nuit de bombardement suivie d'une visite chez un maréchal d'Empire.",
  quand='De juillet à octobre 1806', ou='Boulogne-sur-Mer', avec_='Le maréchal Brune', lieux=['Boulogne-sur-Mer'],
  texte="""Boulogne-sur-Mer, octobre 1806. Vers minuit, une bombe anglaise tombe au milieu de la cour de l'hôpital, tout près du jeune chirurgien de garde.
Après trois ans d'études à Paris, où il a vu passer le cortège du sacre de Napoléon depuis l'entrée de l'Hôtel-Dieu, Basile est devenu chirurgien militaire. Il évite ainsi à sa mère de se ruiner pour lui payer un remplaçant.
## Le camp de Boulogne
Affecté d'abord à Strasbourg, il reçoit en juillet 1806 l'ordre de rejoindre Boulogne-sur-Mer, où se trouve encore la flotte réunie pour envahir l'Angleterre. Il tente en vain de démissionner puis fait la route à pied, par étapes.
Sur les hauteurs de Pont-de-Briques, il découvre la mer pour la première fois. Le port est couvert de bateaux pavoisés, les baraques des camps s'alignent sur les dunes et, au large, la flotte anglaise ressemble à une ville posée sur l'eau.
## La nuit du bombardement
Dans la nuit du 8 au 9 octobre, les Anglais attaquent. La première bombe s'enfonce dans la terre meuble de la cour et n'éclate pas. L'interne et la religieuse qui accompagnent Basile s'enfuient en criant.
Le canon d'alarme tonne, le tocsin sonne dans toutes les églises, les habitants fuient avec leurs familles. Une arme toute nouvelle, la fusée à la Congreve, éclaire la ville comme en plein midi.
[[fusees-1827]]
## La visite de Brune
Les autres chirurgiens sont absents. Basile prépare de quoi secourir les blessés. Vers une heure du matin, le maréchal Brune arrive à cheval avec son état-major et l'interroge. Le jeune homme répond avec assurance. Le maréchal le complimente et fait inscrire son nom sur le registre de l'hôpital.
Basile se voit déjà décoré. Le lendemain matin, un aide de camp vient le chercher de la part du maréchal. Brune le reçoit en robe de chambre, le grand cordon de la Légion d'honneur passé par-dessus. Il l'envoie aussitôt à l'office, soigner son maître d'hôtel qui vient de se blesser à la main.
« Mes illusions s'en allèrent en fumée », écrit Basile.""",
  suite="Mars 1807. Le jeune chirurgien est appelé au grand quartier général de la Grande Armée, à Thorn, en Pologne. Une insurrection a coupé la route."),

 dict(id='episode-11', rang='Épisode 11', titre='Huit jours sans pain', date='27 décembre 2026',
  resume="De Boulogne à Varsovie, une rencontre en patois, des livres abandonnés et huit jours sans un morceau de pain.",
  quand='À partir de mars 1807', ou='De Boulogne à Varsovie', avec_='Amboise et Chaléon, de Vizille', lieux=['Varsovie'],
  texte="""Printemps 1807, faubourgs de Varsovie. Un chirurgien de vingt ans reste planté devant la boutique d'un boulanger. Il a pourtant mangé à sa faim, mais il faut employer la force pour l'en éloigner.
## La colonne de Mayence
Partis de Boulogne le 5 mars, Basile Bonnardon et un chirurgien de marine ont choisi de gagner Mayence à pied, par étapes, pour mieux connaître le pays. Le voyage dure presque un mois, souvent sous la pluie.
À Mayence, un nouvel ordre les attend : rejoindre sans tarder le grand quartier général de la Grande Armée, à Thorn, en Pologne. Une insurrection a coupé la route. Il faut patienter quatre jours, le temps de réunir une colonne de trois mille hommes avec deux canons. Beaucoup sont des conscrits tout juste habillés, qui pour la plupart ne savent pas tirer un coup de fusil. Par bonheur, la colonne ne rencontre aucun obstacle.
À Francfort, le jeune homme s'offre une paire de pistolets et un nécessaire de campagne qui tient dans la poche : une cuillère démontable, un couteau, du fil, des boutons, un miroir et même un flacon d'eau de Cologne. Il gardera cet étui plus de quarante-cinq ans.
## Du patois sur la route
En chemin, les conscrits supplient les officiers de prendre leur sac sur la voiture. Basile s'en agace, quand une voix l'implore en patois des environs de Grenoble. Il répond dans la même langue. L'homme est de Vizille : il s'appelle Amboise et sa famille habite le hameau des Corniers.
Amboise se hisse sur la voiture. Il a pour camarade un nommé Chaléon, en qui Basile reconnaît un voisin et un ami d'enfance. Jusqu'à Cassel, tous deux partagent la voiture, souvent le logement et la table.
Chaléon est un garçon déluré, à qui le service militaire plaît beaucoup, mais il sait à peine lire. La recommandation de son ami lui vaut les galons de caporal, à titre provisoire. Près d'un demi-siècle plus tard, le vieux médecin écrira : « Sa famille ignore même encore ce qu'il est devenu. »
## Douze jours de neige et de glace
Passé Berlin, le pays devient plus triste à chaque étape. Basile arrive à Thorn fatigué et malade. Malgré ses protestations, il est séparé de ses camarades, qui partent pour l'avant-garde. Lui est envoyé à Varsovie, où affluent les malades et les blessés.
Ils sont douze jeunes chirurgiens, conduits par un aide-major bien monté qui ne se soucie guère d'eux. Le trajet dure douze jours, par un temps affreux, dans un pays presque sans routes que la guerre vient de ravager. Ceux qui n'ont pas de cheval portent leurs affaires sur le dos. Basile avait conservé quelques livres pour s'instruire : il doit les abandonner en chemin, faute de trouver quelqu'un à qui les donner.
Ils ont droit à des rations, mais personne n'écoute leurs réclamations. Pendant huit jours, ils ne trouvent pas un morceau de pain et vivent de quelques pommes de terre, achetées aux habitants avec le peu d'argent qui leur reste.
[[table-1615]]
À Varsovie enfin, l'estomac se remplit, mais les yeux ont encore faim. « J'étais comme un idiot fixé devant la boutique des boulangers ou des pâtissiers », avoue Basile.""",
  suite="À Varsovie, ce « pauvre sous-aide », comme il se nomme lui-même, devient chef de service avec environ six cents malades à soigner."),
 dict(id='episode-12', rang='Épisode 12', titre='Un hiver à Varsovie', date='27 décembre 2026',
  resume="Six cents malades, une virtuose au piano et des promenades en traîneau par 27 degrés au-dessous de zéro.",
  quand='1807-1808', ou='Varsovie', avec_='M. et Mme Fontaine', lieux=['Varsovie'],
  texte="""Hiver 1807-1808, autour de Varsovie. Le thermomètre est descendu à vingt-sept degrés au-dessous de zéro. À la lueur des torches, les traîneaux partent au galop dans la nuit.
« C'est l'époque qui offre le plus de plaisir », écrira Basile Bonnardon, qui a vingt et un ans cet hiver-là.
## Six cents malades
Il est arrivé au printemps, malade et à bout de forces. Les principaux palais de la ville servaient alors d'hôpitaux et les médecins du pays ne suffisaient plus. Le jeune chirurgien a été affecté à l'hôpital de l'Enfant-Jésus, tenu par des religieuses dont plusieurs parlent parfaitement le français. Environ six cents soldats, fiévreux ou galeux, l'y attendaient.
Les besoins de la guerre ont fait de lui le chef du service. Ses subordonnés sont pourtant des médecins de la ville, professeurs à la faculté. Lui qui se juge « dépourvu de connaissances convenables » cherche à s'effacer et à profiter de leur savoir.
## Le piano de Mme Fontaine
M. Fontaine, médecin en chef de l'hôpital et l'un des plus savants de Pologne, tient à loger le jeune Vizillois chez lui. La maison a son équipage et de nombreux domestiques en livrée. Mme Fontaine, une quarantaine d'années, parle couramment sept à huit langues et joue du piano en virtuose. « Sa mélodie était parfois si attendrissante qu'elle me faisait répandre des larmes », se souvient Basile.
Au bout de quatre mois, gêné par son manque d'éducation au milieu de tout ce beau monde, il demande un autre logement. Son hôte l'adresse à l'hôtel de la principale loge maçonnique, tenu par un Wurtembergeois. Il y passera huit mois, traité « comme un des enfants de la famille », sans cesser de dîner chez les Fontaine et de fréquenter leur salon.
## Qui était M. Fontaine ?
Les mémoires ne donnent que ce nom. Il s'agit très probablement de <a href="https://fr.wikipedia.org/wiki/Franz_Leopold_Lafontaine">Franz Leopold Lafontaine</a>, ancien médecin du dernier roi de Pologne, qui organisa à Varsovie des hôpitaux pour l'armée française. Sa réputation, l'âge de son épouse et son appartenance à la franc-maçonnerie concordent avec le récit.
[[lafontaine-1797]]
Julie, la petite-fille du docteur, née à Varsovie en 1825, devint princesse de Battenberg. Elle est l'arrière-grand-mère du prince Philip, père du roi Charles III. Basile Bonnardon aurait donc dîné chez des ancêtres du souverain britannique.
## Les plaisirs de l'hiver
Le grand froid dure trois mois. L'air est pur et, pour qui sait se couvrir, le traîneau raccourcit toutes les distances. Les chevaux sont toujours lancés au grand galop. Une simple boussole indique la direction et seuls les bois obligent à faire un détour.
[[varsovie-1804]]
À Varsovie, les familles nobles se font un devoir de recevoir les Français. Elles donnent des bals, où se succèdent mazurkas et valses, ainsi que ces promenades nocturnes en traîneau. Les dames y prennent des glaces au punch et au rhum, ce qui étonne beaucoup le Vizillois.
La bonne société se retrouve également dans les salons des pâtissiers, des Suisses italiens pour la plupart, autour d'une tasse de chocolat. Basile n'en est plus réduit à regarder la vitrine.""",
  suite="Basile achète un jeune cheval polonais, vif et très joli, qu'il espère ramener à Vizille."),
]

VIE = [
 ('1786', "Naissance à Vizille, le 28 juillet.", 'episode-2'),
 ('1800', "Mort de son père. Basile entre comme apprenti graveur à la manufacture du château.", 'episode-4'),
 ('1802', "Départ pour Paris, où il étudie la médecine pendant trois ans.", 'episode-8'),
 ('1806', "Chirurgien militaire, il connaît son premier bombardement à Boulogne-sur-Mer.", 'episode-10'),
 ('1807', "Il rejoint la Grande Armée en Pologne.", 'episode-11'),
 ('1809', "Essling puis Wagram.", ''),
 ('1812', "Mariage. Le repas de noces est servi dans une ferme de Notre-Dame-de-Mésage.", 'prologue'),
 ('1815', "Premier adjoint au maire et commandant de la garde nationale, il accueille Napoléon à l'entrée de Vizille.", ''),
 ('1825', "L'incendie de Vizille détruit sa maison et son journal.", ''),
 ('1836', "L'Académie royale de médecine lui décerne une médaille d'or pour son action en faveur de la vaccine.", ''),
 ('1852', "Il réécrit ses souvenirs de mémoire.", ''),
 ('1863', "Mort de Basile Bonnardon.", ''),
 ('2015', "Les Amis de l'Histoire du Pays Vizillois publient ses mémoires.", 'le-livre'),
]
