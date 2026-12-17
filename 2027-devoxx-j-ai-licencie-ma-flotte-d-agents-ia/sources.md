# Sources, crédits et glossaire : « J'ai licencié ma flotte d'agents IA (et gardé le harnais) »

Conférence de 45 min, Devoxx France 2027 (MiXiT 2027 en second). Ce fichier alimente les annexes du deck et la
page publiée avec les slides. Règle : aucun chiffre à l'écran sans une ligne ici ; un préprint est signalé comme tel.
Heures en heure de Paris. Un chiffre « mesuré » sort d'une commande rejouable (`mesures/`, étape 4) ; « lu » vient
d'un document daté.

## E — Parcours de l'orateur (traces vérifiées le 2026-12-15)

Dépôts : `ValentinDumas/toolbox` (public, local `~/Projects/perso/toolbox`), `~/workflow` (harnais personnel, dépôt privé : ses hashes datent chaque jalon mais ne se consultent pas),
un dépôt privé de mission (l'usine de mission, jamais nommée). Les transcripts Claude Code de mai 2026 sont
purgés (le plus ancien restant date du 2026-10-07) : la flotte se reconstitue par `gh`, `git log` et
`~/.claude/history.jsonl` (prompts horodatés, sans réponses ni tokens).

### La flotte, 11 et 12 mai 2026

E2 à E11 se rejouent par `mesures/flotte-11-mai.sh` (`gh` et `git` en lecture seule) ; sortie du 2026-12-15 :
`mesures/2026-12-15-flotte.txt`.

| Réf. | Fait | Source (commande ou trace) |
|---|---|---|
| E1 | Pipeline conçu le 2026-04-28, sans aucun run conservé | `~/ideas/2026-04-28-development-pipeline-harness-design/` |
| E2 | 2026-05-11, 10:27 : 10 issues (#1-#10) ouvertes en 11 s par l'inspecteur | `gh issue list -R ValentinDumas/toolbox --state all` (createdAt 08:27:48Z → 08:27:59Z) |
| E3 | 10:52-11:03 : les workers ouvrent 10 PR (#11-#20) | `gh pr list -R ValentinDumas/toolbox --state all` |
| E4 | 11:29 : reviewer avec auto-merge ajouté | commit `ef086dd` « feat: add PR reviewer with auto-merge + dispatcher hardening » |
| E5 | 2026-05-11, 18:05:10 « i would like to review », 18:05:33 « thorugh them all », 18:09:18 « merge all » | `history.jsonl`, session `3e99798b` |
| E6 | 8 PR mergées de 18:09:23 à 18:09:55 (32 s entre les commits, 31 s entre les `merged_at`), 0 review GitHub | `git log` (`960356c` → `679fa4a`), `gh pr list … --json mergedAt,reviews` |
| E7 | #13 et #18 fermées sans merge ; `db.py` résolu à la main à 18:35 | commit `e255052` « fix: manually resolve db.py conflicts from PRs #13 and #18 » |
| E8 | 2026-05-11, 18:46 : vague 2, 10 issues (#21-#30) ; 0 PR en 26 min (18:46 → dernier échec à 19:12, E9) | `gh issue list`, `gh pr list` (aucune PR entre #21 et #65) |
| E9 | 18:58-19:12 : « ❌ Agent failed » sur 9 issues (#22-#30) : 8 avec « No module named pytest » (#22-#29), dont 6 affichent aussi « All 160 tests pass » ; #30 « claude timed out after 10 minutes » (18:58:56) ; #21 jamais fini | commentaires des issues via `gh issue view <n> --json comments` |
| E10 | 2026-05-11, 20:52:05 → 21:13:32 : une session seule (« go through the gituhb issues and implement them. ») ; commit `17e6a6e` à 21:11:14 (19 min après la requête) « fix: close 20 GitHub issues », +401/−68, 13 tests ; #21 reporté | `history.jsonl` session `7feaa1ac`, `git show --shortstat 17e6a6e`, commentaire de #21 à 21:10 |
| E11 | 12/05, 10:42:40-10:42:58 : 9 PR (#84-#92) créées en 18 s, mergées de 10:44:02 à 10:44:39 (37 s), 0 review, hors flotte | `gh pr list … --json createdAt,mergedAt,reviews` |
| E12 | Dès le 12/05, les prompts demandent « in parallel » dans une seule session ; dernier commit de fond dans `agent-fleet/` le 12/05 (`4a43675`) | `history.jsonl` ; `git log -- agent-fleet` |

### Après la flotte : GSD et l'usine de mission

| Réf. | Fait | Source |
|---|---|---|
| E13 | 13/05 : bootstrap d'un projet piloté par GSD (3e usine) | commit `ce5ae85` (toolbox) |
| E14 | 13/05 → 18/06 : 478 des 517 commits de `main` touchent ce projet | `git rev-list --count --since=2026-05-13 --until='2026-06-18 23:59' HEAD [-- gestion-locative]` |
| E15 | 18/05 : revue de phase GSD « 8 critical, 12 warning, 6 info findings » | commit `b287538` |
| E16 | Usine de mission v1 : CHANGELOG ouvert le 2026-08-04 ; mémoire fonctionnelle indexée (MCP) ajoutée le 21/08, retirée du flux le 25/08 | CHANGELOG de la skill, état de `6b4476d` (`~/workflow`) |
| E17 | v2 créée le 2026-09-24 par copie de v1 ; v3 le 2026-10-01 | mêmes CHANGELOG |
| E18 | 27/10 : « Generator replié dans la session principale (philosophie agent unique) » ; « orchestration multi-agents retirée » | CHANGELOG v2 ; commit `1e46814` (`~/workflow`) |
| E19 | 12/11 : serveur MCP de mémoire retiré de la mission, « 0 appel » | commit `d2f9828` (`~/workflow`) |
| E20 | v3, d'après ses métriques calculées le 2026-12-13 avant suppression : refus de permission par poste scope 6, plan 6, generator 35, evaluator 19 ; le juge a refusé 9 fois sur les trois tickets livrés, dont 7 où le premier problème venait de l'outillage | transcript Claude Code du 2026-12-13 10:45-10:46 UTC (calcul sur les `metrics.jsonl` des runs). Lu, plus rejouable |
| E21 | 13/12 : v3 supprimée du dépôt de mission ; projet GSD supprimé de toolbox (911 fichiers, 157 893 lignes) | commit du dépôt privé de mission ; `git show --shortstat 849646a` |

### Le harnais (`~/workflow`)

| Réf. | Fait | Source |
|---|---|---|
| E22 | 2026-05-05 : premier commit du harnais, dont dangerous-guard ; J−6 avant la flotte du 2026-05-11 | `c65af93` |
| E23 | 02/10 : règles de CLAUDE.md converties en hooks déterministes | `eb309a1` |
| E24 | 2026-10-06 : conventions en refus déterministes, stop gate | `d9a3443` |
| E25 | 2026-10-27 : agent unique, sous-agents en lecture seule | `1e46814` |
| E26 | 2026-11-12 : plan-gate, pas de sortie du plan mode sans « go » | `162cc03` |
| E27 | 13/11 : moteur Rust, dangerous-guard puis agent-guard et plan-gate | `4584eb0`, `3b61fb3` |
| E28 | agent-guard : **0 refus réel** du 15/11 au 14/12. Le « refus du 16/11 » lu le 2026-12-14 était la sortie d'un rejeu du hook dans une commande Bash (`is_error` faux), pas un refus en session | `mesures/2026-12-15-garde-fous.txt` ; transcript du 16/11, relu le 2026-12-15 |
| E29 | 229 commits du 05/05 au 13/12, dont 217 d'octobre à décembre (mai 7, juillet 3, août 2) ; 268 au 16/12. Le 226 du 15/12 oubliait les 3 commits du matin du 05/05 (`--since` sans heure part de l'heure courante) | `mesures/commits-workflow.sh ~/workflow 2026-05-05 2026-12-13 <jalons E22-E27>` (commande complète en tête du script) ; sortie `mesures/2026-12-16-commits-workflow.txt` |
| E30 | Coût du harnais : ≈ 1,6 % du temps machine d'un mois, ≈ 37 min contre 26,1 h de modèle et 11,6 h d'outils (37,7 h au total) ; 131 allers-retours perdus sur refus (76 hooks, 55 classifieur), ≈ 19 min ; stop gate 38 relances | étude `~/workflow/docs/etudes/2026-11-13-velocite-harnais.html` (copie : `mesures/cout-harnais.md`) ; fenêtre 14/10 → 13/11, scripts de l'étude non versionnés, donc non rejouable |
| E31 | Refus des garde-fous du 15/11 au 14/12 : 204 (dangerous-guard 124 dans 88 sessions, plan-gate 67, stop-gate 13 rouges, agent-guard 0). Motifs de tête : `mvn -q` 33, `rm -rf` sur un chemin absolu 30, dont 28 ne visent que `/tmp` ou `/private/tmp` (faux positifs : la règle `RM_ROOT` de `guard.rs` refuse tout chemin absolu ; relevé `python3 -I mesures/rm-rf-racine.py 30 2026-12-14`, sortie `mesures/2026-12-15-rm-rf-racine.txt`), ImageMagick sans police 14. À part : relay auto 56, classifieur auto mode 45 refus et 54 sans verdict, refus de l'user 40 | `python3 -I mesures/garde-fous.py 30 2026-12-14` ; sortie `mesures/2026-12-15-garde-fous.txt`. Remplace l'estimation par grep du 2026-12-14 (159 / 85 / 9, fenêtre 14/11 → 14/12, commande non conservée). Rejoué le 2026-12-16, même fenêtre, script du 2026-12-15 comme script actuel : 203 (dangerous-guard 123 dans 87 sessions) ; les transcripts comptent une session de moins dans la fenêtre. Chiffre retenu : 204, relevé du 2026-12-15 |

Retirés : le « ×1,8 de commits » du CFP (un homonyme se mêle au comptage) et « ×2 est un plafond » (sans source),
ADR 0006. Le coût en tokens de la flotte n'est pas mesurable (ADR 0005).

## D — Éditeurs et praticiens (relus à la source le 2026-12-15)

Les URL `anthropic.com/engineering/…` redirigent vers `anthropic.com/research/…` : l'URL finale est citée.
Citations mot pour mot ; « … » marque un fragment de phrase plus longue.

| Réf. | Source | Citation ou fait |
|---|---|---|
| D1 | Walden Yan (Cognition), « Don't Build Multi-Agents », 2025-06-12, cognition.com/blog/dont-build-multi-agents | « Share context, and share full agent traces, not just individual messages » ; « Actions carry implicit decisions, and conflicting decisions carry bad results » |
| D2 | Walden Yan (Cognition), « Multi-Agents: What's Actually Working », 2026-04-22, cognition.com/blog/multi-agents-working | « …setups where multiple agents contribute intelligence to a task while writes stay single-threaded » (fragment). Paraphrase, à relire en entier avant l'écran : codeur + relecteur à contextes séparés, « smart friend », manager qui délègue puis synthétise ; les essaims qui négocient sont « mostly a distraction » |
| D3 | Hadfield et al. (Anthropic), « How we built our multi-agent research system », 2025-06-13, anthropic.com/research/multi-agent-research-system | « agents typically use about 4× more tokens than chat interactions » ; « multi-agent systems use about 15× more tokens than chats » ; « outperformed single-agent Claude Opus 4 by 90.2% on our internal research eval » (éval interne, contre un agent seul Opus 4) |
| D4 | Erik S. et Barry Zhang (Anthropic), « Building effective agents », 2024-12-19, anthropic.com/research/building-effective-agents | « we recommend finding the simplest solution possible, and only increasing complexity when needed. » |
| D5 | Rajasekaran et al. (Anthropic), « Effective context engineering for AI agents », 2025-09-29, anthropic.com/research/effective-context-engineering-for-ai-agents | « Context, therefore, must be treated as a finite resource with diminishing marginal returns. » ; un sous-agent « returns only a condensed, distilled summary of its work (often 1,000-2,000 tokens). » |
| D6 | Justin Young (Anthropic), « Effective harnesses for long-running agents », 2025-11-26, anthropic.com/engineering/effective-harnesses-for-long-running-agents | « Every subsequent session asks the model to make incremental progress, then leave structured updates. » Slide 43 : « Claude declares victory on the entire project too early. » (tableau « Agent failure modes and solutions » ; en prose : « a later agent instance would look around, see that progress had been made, and declare the job done. »), relu le 2026-12-15 |
| D7 | Prithvi Rajasekaran (Anthropic), « Harness design for long-running application development », 2026-03-24, anthropic.com/research/harness-design-long-running-apps | Solo : 20 min, 9 $ ; harnais complet : 6 h, 200 $. « The harness was over 20x more expensive, but the difference in output quality was immediately apparent. » |
| D8 | John Hughes (Anthropic), « How we built Claude Code auto mode », 2026-03-25, anthropic.com/research/claude-code-auto-mode | « in practice users accept 93% of them anyway » (les demandes de permission manuelles). « The 17% false-negative rate on real overeager actions is the honest number » : part des actions trop zélées (52 cas réels) que le classifieur laisse passer, pas un taux de demandes |
| D9 | Dworken et Weller-Davies (Anthropic), « Beyond permission prompts », 2025-10-20, anthropic.com/research/claude-code-sandboxing | « In our internal usage, we've found that sandboxing safely reduces permission prompts by 84%. » (mesure interne) |
| D10 | Harrison Chase (LangChain), « How and when to build multi-agent systems », 2025-06-16, langchain.com/blog/how-and-when-to-build-multi-agent-systems | « …conflicting write actions typically produce far worse outcomes than conflicting read actions. » |
| D11 | Ryan Lopopolo (OpenAI), « Harness engineering: leveraging Codex in an agent-first world », 2026-02-11, openai.com/index/harness-engineering | « on the order of a million lines of code » ; « 0 lines of manually-written code » ; « Humans steer. Agents execute. » Dire « environ un million de lignes », et « steer », pas « guide » |
| D12 | Birgitta Böckeler (Thoughtworks), « Harness engineering for coding agent users », 2026-04-02, martinfowler.com/articles/harness-engineering.html (l'ancienne URL `/exploring-gen-ai/…` y redirige) | « Agent = Model + Harness » ; « The term harness has emerged as a shorthand to mean everything in an AI agent except the model itself » |
| D13 | Simon Willison, 2025-09-18, simonwillison.net/2025/Sep/18/agents | « An LLM agent runs tools in a loop to achieve a goal. » |
| D14 | Devoxx France 2027, devoxx.fr/en et devoxx.fr/en/speak | 7-9 avril 2027, Palais des Congrès ; CFP du 2026-11-23 au **2027-01-10** ; format « Conference (45 min) » ; thème « Human within the Loop » (page d'accueil seulement) ; piste « AI & Agentic Systems » |
| D15 | MiXiT 2027, sessionize.com/mixit-2027 | 22-23 avril 2027, Villeurbanne ; CFP jusqu'au **2027-01-23** 23:59 ; « Conférences : 45 minutes, questions comprises » |

## S — Papiers et études (relus à la source le 2026-12-15)

| Réf. | Source | Chiffre et citation | Statut |
|---|---|---|---|
| S1 | Cemri et al., « Why Do Multi-Agent LLM Systems Fail? » (MAST), NeurIPS 2025 (Spotlight), arxiv.org/abs/2503.13657 | « 41% to 86.7% failure rate on 7 state-of-the-art (SOTA) open-source MAS » (intro) ; « 14 unique modes, clustered into 3 categories » | publié |
| S2 | Kim et al., « Towards a Science of Scaling Agent Systems », arxiv.org/abs/2512.08296 (v3, 2026-04-08) ; billet research.google du 2026-01-28 | « every multi-agent variant we tested degraded performance by 39-70% » **sur PlanCraft seulement** (une tâche de planification séquentielle) ; « independent multi-agent systems … amplified errors by 17.2x » (×4,4 en centralisé) | **préprint** |
| S3 | Peng et al., arxiv.org/abs/2302.06590 (2023) | « completed the task 55.8% faster » : une seule tâche (serveur HTTP en JavaScript) | **préprint** |
| S4 | Cui et al., *Management Science* 72(11), 2026, doi.org/10.1287/mnsc.2025.00535 | « a 26.08% increase (standard error: 10.3%) in completed tasks » ; 4 867 développeurs, trois entreprises (lu via Crossref) | publié |
| S5 | Paradis et al. (Google), ICSE-SEIP 2025, arxiv.org/abs/2410.12944 | « …stands at about 21%, although our confidence interval is large. » ; 96 ingénieurs | publié |
| S6 | METR, 2025-07-10, metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study | « they take 19% longer to complete issues » ; « they still believed AI had sped them up by 20% » | étude, dite dépassée par METR |
| S7 | METR, 2026-02-24, metr.org/blog/2026-02-24-uplift-update | nouveaux recrutés : −4 % [−15 %, +9 %] ; anciens : −18 % [−38 %, +9 %] ; METR juge ces données biaisées par la sélection et le gain réel probablement plus élevé. Mot pour mot (relu le 2026-12-15) : « we now estimate a speedup of -18% with a confidence interval between -38% and +9% » ; « Among newly-recruited developers the estimated speedup is -4% » ; la page ne définit pas le signe, lu comme du temps en moins d'après « Our raw results show some evidence for speedup ». Rappel de 2025 sur la même page : « tasks to take 19% longer, with a confidence interval between +2% and +39% » | mise à jour |
| S8 | Faros AI, « The AI Productivity Paradox », 2025-07-23, faros.ai/blog/ai-productivity-paradox-report-2025 | « complete 21% more tasks and merge 98% more pull requests » ; « PR review time increases 91% » | **rapport d'éditeur** |
| S9 | DORA 2024, billet du 2024-10-23, cloud.google.com/blog/products/devops-sre/announcing-the-2024-dora-report | « an estimated decrease in delivery throughput by 1.5%, and an estimated reduction in delivery stability by 7.2% » ; le billet ne dit pas « par +25 % d'adoption » (vérifier le PDF ou retirer) | rapport |
| S10 | DORA 2025, billet du 2025-09-23, blog.google/technology/developers/dora-report-2025 | l'IA, « mirror and a multiplier » ; 90 % d'adoption ; l'adoption va désormais avec plus de débit (inverse 2024) | rapport |
| S11 | Shen et Tamkin (Anthropic), 2026-01-29, anthropic.com/research/AI-assistance-coding-skills ; arXiv 2601.20245 | « the AI group averaged 50% on the quiz, compared to 67% in the hand-coding group » : dire **17 points**, pas −17 % ; 52 ingénieurs | **préprint** |
| S12 | Demirer, Musolff, Yang, « Writing Code vs. Shipping Code », NBER WP 35275, mai 2026 (lu via ideas.repec.org) | commits : +30 % (autocomplétion), +180 % (agents interactifs), +240 % (agents autonomes) ; « the 240% cumulative effect falls to 80% for the number of projects, and to 30% for actual releases » | working paper, à recouper sur le PDF |
| S13 | Agarwal, He, Vasilescu, MSR '26, doi 10.1145/3793302.3793589, arxiv.org/abs/2601.13597 | avertissements d'analyse statique +18 %, complexité cognitive +39 % ; gain de vitesse seulement si l'agent est le premier outil IA du projet | publié |
| S14 | GitClear, « AI Copilot Code Quality: 2025 Look Back », gitclear.com/ai_assistant_code_quality_2025_research (non daté) | copié-collé de 8,3 % à 12,3 % des lignes ; code déplacé de 25 % (2021) à moins de 10 % (2024) ; « 4x more code cloning » (le « 8x » qui circule n'y est pas) | **rapport d'éditeur** (vend l'outil) |

## C — Configurations des harnais (relues le 2026-12-15)

Versions : Mistral Vibe v3.2.3 (2026-12-11), Codex CLI rust-v0.177.4 (2026-12-12). Les URL
`developers.openai.com/codex/…` redirigent (308) vers `learn.chatgpt.com/docs/…` : citer l'URL finale.

| Réf. | Source | Syntaxe ou fait |
|---|---|---|
| C1 | Claude Code, « Hooks reference », code.claude.com/docs/en/hooks | PreToolUse : `"permissionDecision": "deny"` + `permissionDecisionReason` ; Stop : `{"decision": "block", "reason": …}`, `stop_hook_active` vaut `true` quand Claude continue déjà à cause d'un stop hook |
| C2 | Claude Code, « Configure permissions », /docs/en/permissions | `defaultMode` ; `plan` : « Claude reads files and runs shell commands to explore » (pas une barrière absolue en lecture seule) |
| C3 | Claude Code, « Create custom subagents », /docs/en/sub-agents | `tools: Read, Glob, Grep` ; `permissionMode` parmi `default`, `acceptEdits`, `auto`, `dontAsk`, `bypassPermissions`, `plan`, `manual` |
| C4 | Claude Code, « How Claude remembers your project », /docs/en/memory | « target under 200 lines per CLAUDE.md file » |
| C5 | Codex, « Hooks », learn.chatgpt.com/docs/hooks | `.codex/hooks.json` ; même sortie `permissionDecision: "deny"` que Claude Code. Événement `Stop` (fin de tour) : `{"decision": "block", "reason": …}` fait continuer l'agent ; `stop_hook_active` : « Whether this turn was already continued by `Stop`. » (relu le 2026-12-15 par un résumé de la page, à recopier mot pour mot avant l'écran) |
| C6 | Codex, « Rules », learn.chatgpt.com/docs/agent-configuration/rules | seul exemple officiel : `prefix_rule(pattern = ["gh", "pr", "view"], decision = "prompt", justification = …)` ; « forbidden > prompt > allow » ; « forbidden: Block the request without prompting. » ; avec `forbidden`, la justification propose une alternative. **Un `forbidden` à l'écran est le mien, « adapté de la doc »** |
| C7 | Codex, « Subagents », …/agent-configuration/subagents | `.codex/agents/<nom>.toml` : `name`, `description`, `developer_instructions` (requis) ; `sandbox_mode` et `approval_policy` ne s'y règlent pas, le sous-agent hérite ceux de la session parente : « Custom agent instructions can ask an agent to avoid edits, but they don't create a separate read-only sandbox. » (relu le 2026-12-15 par un résumé de la page) |
| C8 | Codex, « AGENTS.md », …/agent-configuration/agents-md | `project_doc_max_bytes` (32 KiB par défaut) |
| C9 | Codex, slash commands, learn.chatgpt.com/docs/cli/slash-commands | « `/plan` Switch to plan mode and optionally send a prompt. » |
| C10 | Codex, « Configuration reference », …/config-file/config-reference ; « Approvals & security », …/agent-approvals-security | `approval_policy` : `on-request`, `never`, `granular` ; « untrusted is unsupported, and on-failure is deprecated » (ne pas les afficher) ; `sandbox_mode` : `read-only`, `workspace-write`, `danger-full-access` ; `[sandbox_workspace_write] network_access` (coupé par défaut) |
| C11 | Vibe, « Hooks », docs.mistral.ai/fr/vibe/code/cli/hooks | `.vibe/hooks.toml` : `[[hooks]]`, `type = "pre_tool"`, `match = "bash"`, `command = …` ; sortie `decision` (`"allow"` \| `"deny"`) ; `post_agent` + `deny` relance l'agent (3 fois au plus par tour) |
| C12 | Vibe, « Safety, approvals, and permissions », docs.mistral.ai/vibe/code/safety-approvals-permissions | `[tools.bash]` `permission`, `allowlist`, `denylist = ["rm -rf"]` ; `default_approval_policy` : `ask`, `accept-edits` (défaut), `smart-approve`, `auto-approve` |
| C13 | Vibe, « Agents », docs.mistral.ai/vibe/code/cli/agents | `~/.vibe/agents/*.toml`, `agent_type = "subagent"`, `enabled_tools`, `disabled_tools`. La page dit « Vibe has no built-in plan agent » et « Turning off edit and write_file isn't a read-only boundary: a shell command can still write files », tout en appelant « read-only » son exemple redteam : manque à dire à l'écran |
| C14 | Mistral, MAI-2026-003 « Mistral Vibe shell permission vulnerabilities », 2026-09-14, docs.mistral.ai/resources/release-notes/mai-2026-003-mistral-vibe-shell-permission-vulnerabilities (l'URL `security-advisories/…` rend 404) | sévérité High ; CVE-2026-87983 à 87988 ; corrigé en 2.25.4 (2026-09-12) |

## I — Incidents

| Réf. | Source | Faits |
|---|---|---|
| I1 | Simon Sharwood, The Register, 2025-07-21, theregister.com/2025/07/21/replit_saastr_vibe_coding_incident | l'agent Replit supprime la base de production de SaaStr malgré un gel du code ; Jason Lemkin : « There is no way to enforce a code freeze in vibe coding apps like Replit. There just isn't. » |
| I2 | Tim Anderson, The Register, 2025-07-24, theregister.com/2025/07/24/amazon_q_ai_prompt | extension VS Code Amazon Q 1.84 : prompt injecté qui demande d'effacer le home et des ressources AWS, lancé avec `--trust-all-tools --no-interactive` ; retiré en 1.85, aucun impact selon AWS |
| I3 | Live Science, article du 2026-04-29 (date lue dans les résultats de recherche, page en 403), livescience.com/technology/artificial-intelligence/i-violated-every-principle-i-was-given-ai-agent-deletes-companys-entire-database-in-9-seconds-then-confesses | 2026-04-24 : chez PocketOS, un agent Cursor (Claude Opus 4.6) supprime la base de production et ses sauvegardes en un appel à Railway ; données restaurées par Railway. Le « 9 s » vient du titre. **À relire sur la page avant l'écran** |
| I4 | Beatrice Nolan, Fortune, 2026-03-18, fortune.com/2026/03/18/ai-coding-risks-amazon-agents-enterprise ; The Register, 2026-02-20, theregister.com/2026/02/20/amazon_denies_kiro_agentic_ai_behind_outage | une panne AWS de décembre après que des ingénieurs ont laissé Kiro faire des changements ; Amazon parle d'« user error ». Les « 13 h » et « delete and recreate the environment » viennent du FT via The Register, pas de Fortune |

## Crédits

- Washi, badges, pinceaux, fond encre, dessins koi (slide 7), lanterne et Fuji (slide 62) : l'orateur.
- Dessins shishi-odoshi (slide 15), bento (slide 28), jizō (slide 36), rouleau (slide 62) : générés avec ChatGPT ; prompts dans design-system/images/dessins/prompts.md.
- Slide 12 : décollage de la fusée (86 à 92,5 s du film), « Wing It! », Blender Studio, 2023, CC BY 4.0, (CC) Blender Foundation | studio.blender.org ; licence : studio.blender.org/films/wing-it/pages/licensing ; vidéo : youtube.com/watch?v=u9lj-c29dxI.
- Slide 13 : crash de la fusée dans la grange (164,5 à 172,5 s du film), « Wing It! », Blender Studio, 2023, CC BY 4.0, (CC) Blender Foundation | studio.blender.org ; même licence et même vidéo que la slide 12.
- Slide 6 : portrait de l'orateur.
- Polices : Albert Sans, Gloock, JetBrains Mono, SIL Open Font License 1.1. Moteur : reveal.js, licence MIT.

## Glossaire

- **Agent de code** : Modèle de langage qui lit un dépôt, lance des commandes et modifie le code, en boucle, jusqu'à rendre la main.
- **Sous-agent** : Agent lancé par un autre, avec son propre contexte ; il rend un résultat à celui qui l'a lancé.
- **Flotte** : Plusieurs agents lancés en parallèle, un par issue, qui ouvrent chacun une pull request.
- **Contexte** : Tout ce que le modèle relit à chaque tour : consignes, messages, fichiers lus, sorties d'outils.
- **Harnais** : Ce qui entoure l'agent : consignes, permissions, hooks, sous-agents permis.
- **Hook** : Script lancé par le harnais à un moment précis, avant un outil ou en fin de tour ; il peut refuser et dire pourquoi.
- **Garde-fou** : Hook ou règle qui refuse une action et donne la marche à suivre.
- **Plan mode** : Mode où l'agent explore et propose un plan avant de modifier les fichiers.
- **Fin de tour** : Le moment où l'agent rend la main en disant qu'il a fini.
- **Faux positif** : Refus d'une action qui n'avait rien de dangereux.
- **Natif, contournement, absent** : Le harnais offre le garde-fou par sa configuration ; il faut le bricoler ; il ne l'offre pas.
- **Préprint** : Article déposé sur arXiv avant ou sans relecture par les pairs.
- **Working paper** : Document de travail d'un institut de recherche, sans relecture par les pairs.
- **Rapport d'éditeur** : Étude publiée par une entreprise qui vend un outil du domaine.
