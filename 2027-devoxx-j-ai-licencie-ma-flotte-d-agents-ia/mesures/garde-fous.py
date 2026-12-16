#!/usr/bin/env python3
"""Refus de vos hooks Claude Code sur N jours, par garde-fou et par motif, d'après les transcripts
(sessions et sous-agents). Python 3.9+, sans dépendance.

Un refus est compté une fois (clé : tool_use_id, ou toolUseID du hook Stop), à la date du message :
- vos garde-fous : `PreToolUse:<outil> hook error: <message>`, nommés par la table GARDES ci-dessous ;
  un hook absent de la table est compté sous « autre hook (<événement>:<outil>) », avec son motif ;
- hook Stop : attachment `hook_blocking_error`, nommé par STOP_GARDES, sinon « autre hook (Stop) » ;
- à part : messages de A_PART (refus qui ne sont pas des garde-fous) ;
- hook en panne : `… hook error: [<commande>]: …`, le stderr d'un hook planté (compté à part) ;
- hors harnais : classifieur auto mode (refus, pas de verdict), garde-fou intégré, refus de l'user.

usage : garde-fous.py [jours] [fin AAAA-MM-JJ]   (défaut 30 jours finissant maintenant ; lit
$CLAUDE_CONFIG_DIR/projects, défaut ~/.claude/projects, en lecture seule)
"""
import collections
import json
import os
import pathlib
import re
import sys
from datetime import datetime, timedelta, timezone

DAYS = int(sys.argv[1]) if len(sys.argv) > 1 else 30
until = (datetime.fromisoformat(sys.argv[2]).replace(tzinfo=timezone.utc) + timedelta(days=1)
         if len(sys.argv) > 2 else datetime.now(timezone.utc))
since = until - timedelta(days=DAYS)

# --- À ADAPTER : le début du message de refus de chacun de vos hooks, et le nom à afficher ---
GARDES = (("Blocked:", "dangerous-guard"), ("plan-gate", "plan-gate"), ("agent-guard", "agent-guard"))
STOP_GARDES = (("Stop gate red", "stop-gate", "tests rouges en fin de tour"),)
A_PART = (("[relay auto]", "relay auto"),)
# ---------------------------------------------------------------------------------------------

PROJECTS = pathlib.Path(os.environ.get("CLAUDE_CONFIG_DIR", pathlib.Path.home() / ".claude")) / "projects"

OUTSIDE = (  # (préfixe du tool_result, catégorie hors harnais)
    ("Permission for this action was denied by the Claude Code auto mode classifier", "classifieur auto mode : refus"),
    ("The server-side auto mode classifier gave no verdict", "classifieur auto mode : pas de verdict"),
    ("Permission for this command was denied by a built-in", "garde-fou intégré de Claude Code"),
    ("The user doesn't want to proceed", "refus de l'user"),
)
HOOK = re.compile(r"^(PreToolUse|PostToolUse):(\w+) hook error: (.*)", re.S)


def motif(text):
    """Première phrase du message, chiffres et chemins neutralisés."""
    first = re.split(r"(?<=[.;(—])\s", text.strip(), maxsplit=1)[0]
    first = re.sub(r"[~/][\w./~-]+", "<chemin>", first)
    return re.sub(r"\d+", "N", first)[:90]


def classify(text):
    m = HOOK.match(text)
    if not m:
        for prefix, cat in OUTSIDE:
            if text.startswith(prefix):
                return "hors", cat, ""
        return None
    body = m.group(3).strip()
    for prefix, name in GARDES:
        if body.startswith(prefix):
            return "harnais", name, motif(body[len(prefix):].lstrip(" :"))
    for prefix, name in A_PART:
        if body.startswith(prefix):
            return "relay", name, f"{m.group(1)}:{m.group(2)}"
    if body.startswith("["):  # stderr d'un hook planté, préfixé de sa commande : une panne, pas un refus
        return "panne", "hook en panne", f"{m.group(1)}:{m.group(2)}"
    return "harnais", f"autre hook ({m.group(1)}:{m.group(2)})", motif(body)


def classify_stop(err, hook):
    for prefix, name, label in STOP_GARDES:
        if err.startswith(prefix):
            return "harnais", name, label
    for prefix, name in A_PART:
        if err.startswith(prefix):
            return "relay", name, hook
    if err.startswith("["):  # stderr d'un hook Stop planté
        return "panne", "hook en panne", "Stop"
    return "harnais", "autre hook (Stop)", motif(err)


def stamp(d):
    try:
        return datetime.fromisoformat(d["timestamp"].replace("Z", "+00:00"))
    except (KeyError, ValueError, AttributeError):
        return None


seen, counts, sessions = set(), collections.Counter(), collections.defaultdict(set)
for f in PROJECTS.rglob("*.jsonl"):
    try:
        if datetime.fromtimestamp(f.stat().st_mtime, timezone.utc) < since:
            continue
        fh = f.open(errors="replace")
    except OSError:  # lien de sous-agent cassé
        continue
    with fh:
        for line in fh:
            if '"is_error":true' not in line and '"hook_blocking_error"' not in line:
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            t = stamp(d)
            if t is None or not since <= t < until:
                continue
            found = []
            if d.get("type") == "user" and isinstance(d.get("message", {}).get("content"), list):
                for b in d["message"]["content"]:
                    if isinstance(b, dict) and b.get("type") == "tool_result" and b.get("is_error"):
                        c = b.get("content")
                        c = " ".join(x.get("text", "") for x in c if isinstance(x, dict)) if isinstance(c, list) else str(c)
                        found.append((b.get("tool_use_id"), classify(c)))
            a = d.get("attachment") or {}
            if a.get("type") == "hook_blocking_error":
                err = a.get("blockingError")
                err = str(err.get("blockingError") if isinstance(err, dict) else err)
                found.append((a.get("toolUseID"), classify_stop(err, a.get("hookName", "?"))))
            for key, cls in found:
                if cls is None or (key, cls[1]) in seen:
                    continue
                seen.add((key, cls[1]))
                counts[cls] += 1
                sessions[cls[1]].add(d.get("sessionId"))

print(f"Refus du {since:%Y-%m-%d %H:%M} au {until:%Y-%m-%d %H:%M} UTC ({DAYS} jours), "
      f"transcripts de {str(PROJECTS).replace(str(pathlib.Path.home()), '~', 1)}, sessions et sous-agents")
for zone, title in (("harnais", "Garde-fous du harnais"), ("relay", "À part (hors garde-fous)"),
                    ("panne", "Hooks en panne (erreur, pas un refus)"), ("hors", "Hors harnais")):
    per = collections.Counter()
    for (z, cat, _), n in counts.items():
        if z == zone:
            per[cat] += n
    print(f"\n{title} : {sum(per.values())}")
    for cat, n in per.most_common():
        print(f"  {n:4d}  {cat}  ({len(sessions[cat])} sessions)")
        if zone == "harnais":
            for (z, c, m), k in sorted(counts.items(), key=lambda kv: -kv[1]):
                if z == zone and c == cat:
                    print(f"        {k:4d}  {m}")
