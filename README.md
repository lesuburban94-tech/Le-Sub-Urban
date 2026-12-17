# Le Sub Urban

Site des concerts filmés au Sub, à Vitry-sur-Seine. Site non officiel. Site officiel de la salle : https://sub.vitry94.fr

- `index.html` : tout le site (aucune installation, il suffit de l'ouvrir dans un navigateur)
- `visuels/` : logos, bannière YouTube (2048 × 1152) et photo de profil (800 × 800)

## Modifier le contenu

Dans `index.html`, cherche `À MODIFIER`. Tout est regroupé à cet endroit :

- `CHAINE` : adresse de la chaîne YouTube
- `EMBED` : `true` lit les vidéos dans la page, `false` renvoie vers YouTube
- `G` : les genres
- `PIN` : le live épinglé en haut de l'accueil et de la page Lives
- `V` : les lives (identifiant YouTube, artiste, titre, genre, format, durée, date)
- `D` : les prochaines dates (date, heure, affiche, style, genres, dernier jour, tarif, fiche officielle, remarque). Une date passée disparaît toute seule

Un modèle de ligne est donné au-dessus de chaque liste. Tant qu'une liste est vide, le site affiche un message d'attente.

## Couleurs

Blanc `#FFFFFF`, prune `#24061F`, mauve clair `#EAD9E6`, mauve moyen `#C9AAC3`.
