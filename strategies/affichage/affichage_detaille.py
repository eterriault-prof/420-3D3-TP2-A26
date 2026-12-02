from modeles import Composant
from strategies.affichage.strategie_affichage import StrategieAffichage


class AffichageDetaille(StrategieAffichage):

    def formater(self, produit: Composant) -> dict:
        donnees = self.donnees_communes(produit)
        donnees["description"] = produit.description
        donnees["nb_ventes"] = produit.nb_ventes
        if produit.est_bundle():
            donnees["nb_items"] = produit.nb_items()
        return donnees
