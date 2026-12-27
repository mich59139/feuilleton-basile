# Préparer les cartes

Ces outils ont servi à découper les six cartes anciennes en petits morceaux (dossier `cartes/`). Ils ne sont utiles que pour ajouter une carte ou un lieu.

1. Déposer les images d'origine à côté de ces fichiers :
   - `teutschland.jpg` : https://archive.org/download/FOLLAROQ1503NOR0001/BSG_FOLLAROQ1503NOR_0001.jpg
   - `france.jpg` : https://iiif.digitalcommonwealth.org/iiif/2/commonwealth:xg94j198q/full/full/0/default.jpg
   - `paris.jpg` : https://iiif.digitalcommonwealth.org/iiif/2/commonwealth:0z7095830/full/full/0/default.jpg
   - `boulogne.jpg` : https://iiif.digitalcommonwealth.org/iiif/2/commonwealth:xw42wb505/full/full/0/default.jpg
   - `varsovie.jpg` : https://cyfrowe.mnw.art.pl/pl/zbiory/998887
   - la carte de Cassini est assemblée par `cassini.py` et `cassini_large.py`.
2. `plat.py` redresse chaque carte sur son cadre et ramène son papier au même ton.
3. `geo.py` contient les positions des lieux et des routes, relevées sur les images d'origine. `grille.py` affiche un extrait quadrillé pour en relever d'autres.
4. `tuiles.py` découpe les cartes et complète `cartes.json`, à recopier dans `sources/`.
