# Coût du harnais : copie de la mesure du 2026-11-13

Copie des chiffres de l'étude « Vélocité du harnais », `~/workflow/docs/etudes/2026-11-13-velocite-harnais.html`
(commit `d9baab7` de `~/workflow`), recopiée le 2026-12-15 pour que le talk ne dépende pas d'un lien. Aucun chiffre
n'est recalculé ici : les scripts de l'étude (`insitu/*.py`) ne sont pas versionnés, la mesure n'est donc pas
rejouable telle quelle. Source E30 de `sources.md`.

## Conditions

- Mesuré le 2026-11-13, sur les 30 jours précédents (transcripts depuis le 2026-10-14).
- Apple M3 Max 14 cœurs, 36 Gio, macOS 26.4.1, zsh ; Claude Code 2.1.323, rtk 0.31.0, hyperfine 1.21.0,
  bats 1.13.0, Python 3.14.4 ; `~/workflow` à `9edb7aa`.
- Hooks d'un même événement en parallèle : le coût d'un événement est celui de son hook le plus lent.

## Chiffres

| Mesure | Valeur |
|--------|--------|
| Part du temps machine d'un mois passée dans le harnais | ≈ 1,6 % : ≈ 37 min contre 26,1 h de modèle et 11,6 h d'outils |
| Allers-retours modèle perdus sur refus | 131 (76 d'un hook, 55 du classifieur auto mode), ≈ 19 min |
| Reprise après un refus | p50 4,4 s (une inférence de plus) |
| Relances du stop gate | 38 en 30 jours, p50 15,0 s, 535 s au total, aucun rouge |
| Hooks d'un appel Bash | ≈ 12 ms en micro-benchmark, ≈ 30 ms in situ (facteur ×2,3) |
| Modèle avant son premier bloc | p50 3,4 s |

## Répartition des ≈ 37 min (minutes sur 30 jours)

| Poste | Minutes |
|-------|---------|
| Refus d'un hook (76, reprise plafonnée à 60 s) | 11,9 |
| Relances du stop gate | 8,9 |
| Refus du classifieur (55 depuis le 2026-11-03) | 7,3 |
| Hooks Pre et Post Bash | 6,8 (**estimé** : appels × micro p50 × 2,3) |
| Fins de tour sans relance | 2,7 |

## Limites recopiées de l'étude

- Le facteur in situ et les comptes de refus dépendent de la version de Claude Code et du mode de permission.
- Les refus de cette étude (fenêtre 14/10 → 13/11) ne se comparent pas à `AAAA-MM-JJ-garde-fous.txt`
  (fenêtre 15/11 → 14/12, autre périmètre : refus du harnais seul, hooks en panne et relay à part).
