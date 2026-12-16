# 🧯 J'ai licencié ma flotte d'agents IA (et gardé le harnais)

> **Devoxx France 2027** · Conference 45 min · submitted to the CFP

[![Slides](https://img.shields.io/badge/🖥️_Open_the_slides-online-blue)](https://valentindumas.github.io/talks/2027-devoxx-j-ai-licencie-ma-flotte-d-agents-ia/)

---

## 📖 Overview

On May 11, 2026, a fleet of AI agents opened issues, coded and merged on one of my repositories: 8 pull requests
merged in 32 seconds, none reviewed. I let the fleet go. One agent writes, the others only read, and a harness of
four guards around it refuses what I would have refused. This talk replays that evening from GitHub, then measures
the guards: what they refuse, how often, and what they cost.

---

## 📦 What's Inside

| File / Folder | Description |
|---------------|-------------|
| `index.html` | Slide deck (reveal.js, French), works offline; press `S` for the speaker notes |
| `slides.pdf` | Same deck as PDF, one page per slide |
| `sources.md` | Every number and quote of the deck, with its source |
| `mesures/` | The three scripts of slide 62, and the method to measure the cost of a harness |
| `assets/`, `design-system/` | Images, theme, fonts (SIL Open Font License) and reveal.js used by the deck |

---

## 🔧 The three scripts

Read-only. Python 3.9+ and bash; `flotte.sh` also needs `gh` (logged in) and `jq`.

| Script | What it shows | Usage |
|--------|---------------|-------|
| `garde-fous.py` | Refusals of your Claude Code hooks, by guard and by reason | `python3 mesures/garde-fous.py [days] [end]` |
| `flotte.sh` | One day of agents replayed from GitHub | `mesures/flotte.sh <owner/repo> <YYYY-MM-DD> [clone]` |
| `commits-workflow.sh` | The pace of your harness repository, in commits | `mesures/commits-workflow.sh [repo] [start] [end]` |

`garde-fous.py` names its guards in a table at the top of the file (`GARDES`): replace it with the first words of
your own hooks' refusal messages. A hook missing from the table is still counted, under « autre hook ».

---

## 🔗 Links

- 🖥️ [Slides online](https://valentindumas.github.io/talks/2027-devoxx-j-ai-licencie-ma-flotte-d-agents-ia/)
- 📄 [Slides as PDF](./slides.pdf)
- 🌐 [All my talks](https://craft-agents.com/talks)
