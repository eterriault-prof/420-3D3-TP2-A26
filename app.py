from flask import Flask, render_template, request
from catalogue import Catalogue

app = Flask(__name__)
catalogue = Catalogue("data/catalogue.json")


@app.route("/")
def index():
    tri = request.args.get("tri", "nom")
    affichage = request.args.get("affichage", "compact")


    # ===== AJOUTER DU CODE ICI POUR INSTANCIER VOS STRATÉGIES APRÈS LE REFACTORING =====
    from strategieTri import (StrategieTriParNom, StrategieTriParPopularite, StrategieTriParPrix)
    from strategieAffichage import(StrategieAffichageCompact, StrategieAffichageDetaille)
    strategies_tri = {
        "nom": StrategieTriParNom(),
        "prix": StrategieTriParPrix(),
        "popularite": StrategieTriParPopularite(),
    }
    strategies_affichage = {
        "compact": StrategieAffichageCompact(),
        "detaille": StrategieAffichageDetaille(),
    }

    strategie_tri = strategies_tri[tri]

    strategie_affichage = strategies_affichage[affichage]

    produits = catalogue.afficher_produits(strategie_tri, strategie_affichage)
    # ===================================================================================

    return render_template(
        "catalogue.html",
        produits=produits,
        tri_actif=tri,
        affichage_actif=affichage,
    )


@app.route("/produit/<int:id>")
def detail(id: int):
    produit = catalogue.obtenir(id)
    if produit is None:
        return "Produit introuvable", 404

    return render_template("produit.html", produit=produit)


if __name__ == "__main__":
    app.run(debug=True)
