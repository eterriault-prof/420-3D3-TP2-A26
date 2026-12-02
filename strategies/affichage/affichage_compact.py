from modeles import Composant
from strategies.affichage.strategie_affichage import StrategieAffichage


class AffichageCompact(StrategieAffichage):

    def formater(self, produit: Composant) -> dict:
        return self.donnees_communes(produit)
