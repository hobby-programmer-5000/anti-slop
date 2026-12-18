# Anti-Slop

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [中文](README.zh.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md)

Une compétence qui audite les défaillances des sorties d'IA avant leur livraison : hallucinations et citations fabriquées, fausses déclarations d'achèvement, chiffres non vérifiés, flatterie (sycophancy), dérive par rapport aux instructions, connaissances périmées, terminologie inventée, omission de la revue des données personnelles et des métadonnées, et slop de faible qualité.

## Structure

| Fichier | Rôle |
|---|---|
| `SKILL.md` | Règles centrales et boucle DECODE → GROUND → BUILD → AUDIT → REPORT |
| `references/failure-taxonomy.md` | Carte des types de défaillance avec liens vers les preuves |
| `references/audit-checklist.md` | Liste de contrôle A–Z avant soumission |
| `references/evidence-ledger.md` | Modèles d'enregistrement des affirmations, chiffres, citations et données personnelles |
| `evals/` | Cas de test A/B |
| `scripts/guard.py` | Vérifications déterministes avant remise (bibliothèque standard uniquement) |

## Utilisation

Copiez `SKILL.md` et `references/` dans votre répertoire de compétences, et configurez l'agent pour lire `SKILL.md` avant le travail.

Avant de remettre un fichier, lancez `python scripts/guard.py --lang fr <chemin>`. Avec `--lang`, vous indiquez la langue dans laquelle le texte doit être écrit, et le script signale aussi les lignes qui ne sont pas dans cette langue (par exemple un paragraphe en anglais dans un rapport en français). Copiez aussi `scripts/` dans votre répertoire de compétences.

## État

- Licence : MIT pour la compétence et le code (`LICENSE`), CC BY 4.0 pour la documentation (`LICENSE-DOCS`)
- Traductions : chaque README localisé est un brouillon assisté par machine et n'a pas été relu
