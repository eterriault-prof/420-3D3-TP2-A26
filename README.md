# TP2 — Catalogue GameNeuve

Catalogue de produits numériques du studio fictif **GameNeuve**, implémenté avec Flask.

## Prérequis

- Python 3.10+/
- Flask

Dans un environnement virtuel, installer Flask avec la commande suivante :
```bash
pip install flask
```

## Démarrage

```bash
python app.py
```

Le site est ensuite accessible à l'adresse : [http://localhost:5000](http://localhost:5000)

## Structure du projet

```
app.py                      ← application Flask (seule la section balisée est modifiée)
catalogue.py                ← charge les produits et délègue aux stratégies
modeles/                    ← patron Composite
    composant.py            ← Composant (abstraite)
    feuille.py              ← Feuille (abstraite)
    composite.py            ← Composite (abstraite)
    produit_numerique.py    ← ProduitNumerique (jeu ou DLC)
    bundle.py               ← Bundle (regroupement avec rabais)
strategies/                 ← patron Stratégie
    tri/                    ← StrategieTri, TriParNom, TriParPrix, TriParPopularite
    affichage/              ← StrategieAffichage, AffichageCompact, AffichageDetaille
templates/                  ← gabarits HTML (ne pas modifier)
static/                     ← feuilles de style (ne pas modifier)
data/catalogue.json         ← données du catalogue (ne pas modifier)
```

## Consignes

Voir l'énoncé du TP2 pour les détails du travail à réaliser.