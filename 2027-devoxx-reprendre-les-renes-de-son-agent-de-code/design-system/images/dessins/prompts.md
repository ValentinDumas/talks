# Prompts des petits dessins

Petits dessins sur tache de pinceau, dans le style des trois dessins des cartes de shodo.studio (`lanterne.png`,
`koi.png`, `fuji.png`). Chaque prompt se colle tel quel dans un générateur d'images (en anglais, les générateurs
le suivent mieux). Seuls le sujet et la palette changent d'un prompt à l'autre.

## Le style

- **Sujet** : un seul objet japonais simple, lisible à 140 px. Pas de personnage, pas de texte, pas de décor.
- **Tache** : aquarelle saumon `#F5A06A`, qui pâlit vers `#FDD9C2`, au bord brossé à sec. Le motif la déborde d'un côté.
- **Trait** : encre noire `#181818`, épaisseur variable, discontinu, formes non fermées.
- **Couleurs** : 2 ou 3 teintes en aplats décalés du trait. Le papier blanc laissé en réserve fait la lumière.
- **Palettes déjà prises** : rose pâle (papier), vermillon et or (vivant), indigo et blanc bleuté (tissu, paysage).
  Une nouvelle teinte garde la même saturation douce (vert mousse, vert matcha).

## Générer, nettoyer, ranger

1. Générer 2 à 4 essais par sujet. Si le générateur ne sait pas rendre de fond transparent, demander un fond
   **blanc uni** : le nettoyage l'enlève.
2. Déposer l'essai retenu dans `images/sources/dessins/<nom>.png`.
3. Nettoyer depuis `design-system/`. La commande rend transparent le blanc relié au bord du cadre, et seulement
   lui, si bien que le blanc des reflets et du papier reste opaque :

   ```zsh
   magick images/sources/dessins/<nom>.png -alpha set -bordercolor white -border 1 -fuzz 8% \
     -fill none -draw 'color 0,0 floodfill' -shave 1x1 -trim +repage -resize '800x800>' \
     images/dessins/<nom>.png
   magick identify -format '%f %wx%h %[channels]\n' images/dessins/<nom>.png   # attendu : srgba
   ```

   Un trait discontinu laisse fuir le remplissage dans le motif : si un blanc intérieur devient transparent,
   baisser `-fuzz` à 4 %, ou fermer la fuite d'un point blanc cassé (`#FEFEFE`) avant de relancer.
4. Ajouter le nom au tableau « Fichiers » du README, poser le dessin dans `modele/index.html` (carte à 140 px,
   intercalaire à 360 px), capturer, puis refaire `modele/planche.jpg`.

## Les prompts du talk « Reprendre les rênes de son agent de code »

| Fichier | Sujet | Partie du talk | Palette |
|---|---|---|---|
| `sac.png` | sac de voyageur en furoshiki | 1. Le sac à dos (intercalaire 6) | indigo, blanc bleuté |
| `rouleau.png` | rouleau de papier très long | 2. Où partent les tokens | rose pâle, rose saumon |
| `jizo.png` | trois jizō de pierre moussus | 3. Le cimetière des outils | vermillon, vert mousse |
| `bol-the.png` | bol de matcha qui déborde | 4. Chérie, j'ai rétréci la fenêtre | vert matcha, indigo |
| `bento.png` | bento rangé en cases | 5. Lundi matin | vermillon, or |

### `sac.png` : le contexte qu'on porte à chaque tour

> Small Japanese ink-and-watercolor illustration of a traditional traveler's backpack made from a tied furoshiki
> cloth bundle with two shoulder straps, visibly overstuffed, with three or four rolled paper scrolls poking out of
> the top knot, centered on a pale orange dry-brush watercolor blot (salmon orange #F5A06A fading to pale peach
> #FDD9C2 at the edges, visible bristle marks, a few splatters and brush filaments arcing on one side). The bundle
> slightly overflows the blot on one side. Loose, broken black sumi ink outline (#181818) with variable line width,
> thin in curves and thicker at pressure points, lines that stop and restart and do not close the shapes; only a
> few interior strokes (cloth folds, the knot). Flat watercolor fills laid beside the ink line, slightly
> off-register, with soft grain, leaving white paper highlights; the scrolls are left as white paper. Limited
> palette: indigo blue #186090 to #184878 and pale bluish white #D8F0F0. Quick sumi-e sketch feel, hand-painted,
> no drop shadow, no digital gradient, no glow, no 3D, no text, no character, no background scenery. Plain white
> background, square composition, subject fills about 80 % of the frame, readable at 140 px.

### `rouleau.png` : la conversation relue en entier

> Small Japanese ink-and-watercolor illustration of a very long handscroll (emakimono) half unrolled, its blank
> paper strip spilling out and folding over itself in loose loops, the wooden roller still thick with paper,
> centered on a pale orange dry-brush watercolor blot (salmon orange #F5A06A fading to pale peach #FDD9C2 at the
> edges, visible bristle marks, a few splatters and brush filaments arcing on one side). The paper strip overflows
> the blot on one side. Loose, broken black sumi ink outline (#181818) with variable line width, thin in curves and
> thicker at pressure points, lines that stop and restart and do not close the shapes; only a few interior strokes
> (the roller, one or two folds). Flat watercolor fills laid beside the ink line, slightly off-register, with soft
> grain; the paper strip is left as white paper with a pale pink edge. Limited palette: pale pink #F0C0C0 and
> salmon pink #F09090 for the roller ends, the cord and the edge of the paper. Quick sumi-e sketch feel,
> hand-painted, no drop shadow, no digital gradient, no glow, no 3D, no text, no writing, no calligraphy, no
> character, no background scenery. Plain white background, square composition, subject fills about 80 % of the
> frame, readable at 140 px.

### `jizo.png` : les outils chargés pour rien

> Small Japanese ink-and-watercolor illustration of three small weathered stone jizō statues standing in a row,
> simple rounded shapes with smooth round heads and no facial features, each wearing a faded red cloth bib, their
> stone covered in patches of moss, centered on a pale orange dry-brush watercolor blot (salmon orange #F5A06A
> fading to pale peach #FDD9C2 at the edges, visible bristle marks, a few splatters and brush filaments arcing on
> one side). The row slightly overflows the blot on one side. Loose, broken black sumi ink outline (#181818) with
> variable line width, thin in curves and thicker at pressure points, lines that stop and restart and do not close
> the shapes; only a few interior strokes (cracks in the stone, the bib folds). Flat watercolor fills laid beside
> the ink line, slightly off-register, with soft grain, leaving white paper highlights; the stone stays mostly
> white paper with a light grey ink wash. Limited palette: vermilion red #D80000 to #F03018 for the bibs and soft
> moss green #8DA870 to #6E8A55. Quick sumi-e sketch feel, hand-painted, no drop shadow, no digital gradient, no
> glow, no 3D, no text, no face, no background scenery. Plain white background, square composition, subject fills
> about 80 % of the frame, readable at 140 px.

### `bol-the.png` : la fenêtre trop pleine

> Small Japanese ink-and-watercolor illustration of a rustic chawan tea bowl seen slightly from above, filled to the
> brim with frothy green matcha that overflows the rim and runs down one side in a few drips, centered on a pale
> orange dry-brush watercolor blot (salmon orange #F5A06A fading to pale peach #FDD9C2 at the edges, visible
> bristle marks, a few splatters and brush filaments arcing on one side). The spill slightly overflows the blot on
> one side. Loose, broken black sumi ink outline (#181818) with variable line width, thin in curves and thicker at
> pressure points, lines that stop and restart and do not close the shapes; only a few interior strokes (the foot
> ring, the glaze drip). Flat watercolor fills laid beside the ink line, slightly off-register, with soft grain,
> leaving white paper highlights on the foam and the rim. Limited palette: matcha green #9DB86A to #6E9A4A and
> indigo glaze #186090 to #184878. Quick sumi-e sketch feel, hand-painted, no drop shadow, no digital gradient, no
> glow, no 3D, no text, no character, no background scenery. Plain white background, square composition, subject
> fills about 80 % of the frame, readable at 140 px.

### `bento.png` : le contexte trié, lecture bornée

> Small Japanese ink-and-watercolor illustration of an open lacquered bento box seen from directly above, neatly
> divided into four compartments: white rice with a single pickled plum, rolled tamagoyaki omelette slices, a few
> vegetables, a small fish, centered on a pale orange dry-brush watercolor blot (salmon orange #F5A06A fading to
> pale peach #FDD9C2 at the edges, visible bristle marks, a few splatters and brush filaments arcing on one side).
> One corner of the box slightly overflows the blot. Loose, broken black sumi ink outline (#181818) with variable
> line width, thin in curves and thicker at pressure points, lines that stop and restart and do not close the
> shapes; only a few interior strokes (the dividers, the food shapes). Flat watercolor fills laid beside the ink
> line, slightly off-register, with soft grain; the rice is left as white paper. Limited palette: vermilion red
> lacquer #D80000 to #F03018 and golden yellow #F0A800. Quick sumi-e sketch feel, hand-painted, no drop shadow, no
> digital gradient, no glow, no 3D, no text, no chopsticks, no character, no background scenery. Plain white
> background, square composition, subject fills about 80 % of the frame, readable at 140 px.

## Candidats pour un autre talk

Sablier ou bâton d'encens (le coût qui passe), tasuki de l'ekiden (le relais entre sessions), torii (la carte du
dépôt), daruma (se relever après compaction), bonsaï taillé (moins mais mieux). Même prompt, sujet et palette
changés.
