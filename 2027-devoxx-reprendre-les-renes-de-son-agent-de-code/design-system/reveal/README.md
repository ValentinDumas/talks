# reveal.js embarqué

Copié le 2026-12-13 depuis `~/Projects/esgi-cours-java-s2/outillage/render/reveal/`, pour que chaque deck s'ouvre
sans réseau (une salle de conférence ne garantit pas le Wi-Fi) :

- `reveal.js`, `reveal.css`, `reset.css` : paquet `npm pack reveal.js@5.2.1` selon le cours (la bannière de
  `reveal.js` dit 5.2.0), licence MIT (`LICENSE`).
- `notes.js` : plugin de vue présentateur du même paquet (touche `S`), même licence.

Un deck les charge par chemin relatif, par exemple depuis `<talk>/index.html` :
`../design-system/reveal/reveal.js`. Les polices sont dans `../polices/` (Albert Sans, Gloock, JetBrains Mono NL,
licence SIL OFL 1.1, texte dans `ofl-<famille>.txt`), chargées par `../talk.css`.

Monter de version : remplacer ces fichiers par ceux du nouveau paquet, ouvrir `../modele/index.html` et un deck au
navigateur, vérifier la vue présentateur et l'export PDF (`?print-pdf`).
