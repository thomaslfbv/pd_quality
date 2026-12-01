# pd_quality

`pd_quality` est une librairie légère qui s'intègre directement à Pandas pour auditer rapidement la santé de vos DataFrames.
Elle ajoute un accesseur `.quality` à n'importe quel `DataFrame` et génère un rapport visuel (terminal ou Jupyter) sans avoir à réécrire les mêmes lignes Pandas à chaque projet.

## Installation

```bash
# version texte minimale
pip install pd_quality

# version visuelle (recommandée) — ajoute le rendu coloré en terminal
pip install "pd_quality[rich]"
```

### Dependency compatibility

| Python | pandas | NumPy |
| --- | --- | --- |
| 3.8–3.10 | 1.5.0 or later | 1.20.0 or later, below 2 |
| 3.11 or later | 2.2.2 or later | Any version supported by the selected pandas and Python |

These are package constraints. The selected pandas release may require a higher
NumPy minimum. The split preserves older pandas on Python 3.8–3.10 and allows
both NumPy generations on newer Python. Python package metadata cannot select a
dependency based on the installed version of another dependency. As a result,
Python 3.9–3.10 environments using NumPy 2 and Python 3.11+ environments using
pandas below 2.2.2 fall outside these bounds, even if a specific pair works.
Older pandas wheels such as 1.5.3 can fail at import with NumPy 2. The first
pandas wheels supporting both NumPy generations shipped in
[pandas 2.2.2](https://pandas.pydata.org/docs/whatsnew/v2.2.2.html).

On pushes and pull requests, CI builds the wheel and source archive and runs the
tests against the installed wheel outside the checkout, with and without Rich.
The matrix covers pandas 1.5.0 and 1.5.3, the pandas 2.2.2 boundary with both
NumPy generations, and current dependencies on Python 3.14.

### Release tag preflight

Before creating a tag or GitHub release, run the following from the intended
release checkout with Python 3.11 or later. Replace the example with the proposed
tag. The command exits unsuccessfully unless it matches `v` followed by the
exact project version in `pyproject.toml`.

```bash
python scripts/check_release_tag.py v0.3.1
```

CI checks the actual tag on tag pushes. The release workflow independently
compares the release tag with the installed distribution version before publishing.

## Utilisation

```python
import pandas as pd
import pd_quality  # enregistre l'accesseur df.quality

df = pd.read_csv("mes_donnees.csv")
df.quality.report()
```

## Aperçu

### Terminal (avec `rich`)

```text
╭───────────────────────────── 📊 Vue d'ensemble ──────────────────────────────╮
│ Lignes   Colonnes   Mémoire   Doublons                                       │
│ 1,003       6       0.19 MB      3                                           │
╰──────────────────────────────────────────────────────────────────────────────╯
╭─────────────────────────── 🔍 Valeurs manquantes ────────────────────────────╮
│ ┏━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓ │
│ ┃ Colonne      ┃      Manquants ┃        % ┃ Distribution                  ┃ │
│ ┡━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━╇━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩ │
│ │ segment      │            301 │    30.0% │ ██████░░░░░░░░░░░░░░          │ │
│ │ age          │             81 │     8.1% │ ██░░░░░░░░░░░░░░░░░░          │ │
│ │ city         │             50 │     5.0% │ █░░░░░░░░░░░░░░░░░░░          │ │
│ └──────────────┴────────────────┴──────────┴───────────────────────────────┘ │
╰──────────────────────────────────────────────────────────────────────────────╯
╭───────────────────────────────── 🏷️  Types ──────────────────────────────────╮
│ str      3                                                                   │
│ float64  2                                                                   │
│ int64    1                                                                   │
╰──────────────────────────────────────────────────────────────────────────────╯
╭──────────────────────────────── 💡 Remarques ────────────────────────────────╮
│ ⚠ Colonnes constantes (1) : country                                          │
╰──────────────────────────────────────────────────────────────────────────────╯
```

> Dans un vrai terminal, les pourcentages et barres sont colorés : **vert** < 5 %, **jaune** 5–30 %, **rouge** ≥ 30 %.

### Jupyter Notebook

Dans un notebook, le même appel renvoie automatiquement un rendu HTML : KPI cards, mini-barres de progression CSS, badges colorés. Aucune action supplémentaire — l'environnement est détecté automatiquement.

## Ce que le rapport contient

- **Vue d'ensemble** : nombre de lignes / colonnes, empreinte mémoire, doublons
- **Valeurs manquantes** : count, pourcentage et barre de distribution par colonne (triés du pire au meilleur)
- **Types** : récapitulatif des dtypes
- **Remarques** : colonnes constantes (souvent à supprimer) et colonnes 100 % uniques (candidates clé primaire)

## API

```python
df.quality.report()                          # en dernière ligne de cellule : un seul rendu HTML
report = df.quality.report(display=True)     # affiche même lors d’une affectation
report = df.quality.report(display=False)    # silencieux, retourne juste l'objet

# Accès programmatique
report["shape"]          # accès par clé (rétro-compatible)
report.missing           # DataFrame des manquants
report.constant_cols     # liste
report.unique_cols       # liste
```

Méthodes individuelles disponibles si tu n'as besoin que d'un check :

```python
df.quality.check_missing()     # DataFrame: Missing, Percentage (%)
df.quality.check_duplicates()  # int
df.quality.check_types()       # Series des dtypes
```

## Licence

MIT — voir `LICENSE`.
