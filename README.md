# Basile Bonnardon : le feuilleton

Feuilleton historique des Amis de l'Histoire du Pays Vizillois, d'après *Les mémoires de Basile Bonnardon*.

En ligne : https://mich59139.github.io/feuilleton-basile/

## Le principe

Chaque épisode est une affiche : un paysage d'époque imprimé en noir sur une couleur et un objet du récit devenu géant, glissé derrière le premier plan.

Sous l'affiche, le texte se déroule d'un côté et les illustrations se succèdent de l'autre au rythme de la lecture : gravures anciennes imprimées à la couleur de l'épisode, tableaux, photographies, objets détourés et cartes d'époque. L'épisode suivant arrive à la fin de la page, sans avoir à cliquer.

L'accueil empile les affiches, rangées par période. La page « La carte » réunit six cartes anciennes et trois parcours guidés.

## Ajouter un épisode

1. Compléter `sources/textes.py` (texte, date, lieux) et `sources/scenes.py` (couleur, paysage, objet, titre).
2. Déposer le paysage dans `images/scenes/` (un fichier `.jpg` et un masque `.webp` dont la partie opaque est le premier plan) et les objets détourés dans `images/objets/`.
3. Déposer les autres illustrations dans `images/vues/` : `NOM.webp` (1 000 à 1 400 pixels de haut) et `NOM-p.webp` (620 pixels de haut) pour les petits écrans.
4. Compléter `sources/vues.py` : la légende et le crédit de chaque image puis, passage par passage, ce que le volet montre.
5. Compléter `sources/carte.py` : la période de l'épisode et les étapes du parcours guidé. Les lieux et les routes sont dans `sources/cartes.json` ; pour en ajouter, voir `sources/cartes/LISEZMOI.md`.
6. Lancer `python3 sources/construit.py` puis `python3 sources/apercus.py` (image affichée par Facebook).
