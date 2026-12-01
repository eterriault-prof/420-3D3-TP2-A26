# Partie Rayane — Patron Composite

## Étapes

1. **Copie du projet** : copie exacte de `TP2-PROG` (sans le dossier `.git`).
2. **Suppression de `models.py`** : l'ancien fichier utilisait des boucles imbriquées sur 3 niveaux et des `isinstance`.
3. **Création du dossier `modeles/`**, une classe par fichier :

   | Fichier | Classe | Rôle |
   |---|---|---|
   | `composant.py` | `Composant` (abstraite) | Contrat commun : attributs, `prix_total()`, `prix_brut()`, `nb_items()`, `est_bundle()` |
   | `feuille.py` | `Feuille` (abstraite) | Produit sans enfants : `nb_items()` = 1, `est_bundle()` = False |
   | `composite.py` | `Composite` (abstraite) | Regroupement : `enfants`, `ajouter()`, somme **récursive** des prix et des items |
   | `produit_numerique.py` | `ProduitNumerique` | Jeu ou DLC, son prix est `prix` |
   | `bundle.py` | `Bundle` | Applique son `rabais` sur le prix de ses enfants |
   | `__init__.py` | — | Permet `from modeles import ...` |

4. **Calcul récursif** : un bundle demande `prix_brut()` à chacun de ses enfants, sans savoir si c'est un jeu ou un autre bundle. Ça marche donc à n'importe quel niveau d'imbrication, sans cas particulier.
5. **Arrondi** : `prix_total()` arrondit seulement le résultat final. Arrondir à chaque niveau donnait 61,77 $ au lieu de 61,78 $ pour le Méga Pack.
6. **`catalogue.py`** : nouveaux imports, types `Composant`, et `_charger()` sans répétition des attributs communs. `afficher_produits()` n'a pas changé (c'est la partie de Michel).
7. **Tests** : mêmes prix et mêmes nombres d'items qu'avant pour les 10 produits ; toutes les pages du site répondent.

## Lancer

```bash
pip install flask
python app.py
```
