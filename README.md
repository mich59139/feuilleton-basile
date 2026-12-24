# Le feuilleton de Basile Bonnardon

Feuilleton historique des Amis de l'Histoire du Pays Vizillois, d'après *Les mémoires de Basile Bonnardon*.

En ligne : https://mich59139.github.io/feuilleton-basile/

## Le principe

Chaque épisode est une affiche : un paysage d'époque imprimé en noir sur une couleur et un objet du récit devenu géant, glissé derrière le premier plan.

## Ajouter un épisode

1. Compléter `sources/textes.py` (texte, date, lieux) et `sources/scenes.py` (couleur, paysage, objet, titre).
2. Déposer le paysage dans `images/scenes/` (un fichier `.jpg` et un masque `.webp` dont la partie opaque est le premier plan) et l'objet détouré dans `images/objets/`.
3. Déposer les images du texte dans `images/`, avec une copie de 640 pixels de large dans `images/petit/`.
4. Lancer `python3 sources/affiches.py`, `python3 sources/construit.py` puis `python3 sources/apercus.py`.
