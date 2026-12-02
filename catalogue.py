import json
from modeles import Composant, ProduitNumerique, Bundle
from strategies.tri import StrategieTri
from strategies.affichage import StrategieAffichage


class Catalogue:

    def __init__(self, chemin_json: str):
        self._produits: dict[int, Composant] = {}
        self._charger(chemin_json)

    def _charger(self, chemin: str) -> None:
        with open(chemin, encoding="utf-8") as f:
            donnees = json.load(f)

        for d in donnees:
            commun = {
                "id": d["id"],
                "nom": d["nom"],
                "description": d["description"],
                "nb_ventes": d["nb_ventes"],
                "image_url": d["image_url"],
            }
            if d["type"] == "produit":
                produit = ProduitNumerique(prix=d["prix"], **commun)
            else:
                produit = Bundle(rabais=d.get("rabais", 0.0), **commun)
            self._produits[produit.id] = produit

        for d in donnees:
            if d["type"] == "bundle":
                bundle = self._produits[d["id"]]
                for enfant_id in d.get("enfants", []):
                    bundle.ajouter(self._produits[enfant_id])

    def tous(self) -> list[Composant]:
        return list(self._produits.values())

    def obtenir(self, id: int) -> Composant | None:
        return self._produits.get(id)

    def afficher_produits(self, tri: StrategieTri,
                          affichage: StrategieAffichage) -> list[dict]:
        produits = tri.trier(self.tous())
        return [affichage.formater(produit) for produit in produits]
