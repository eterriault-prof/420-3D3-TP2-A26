from modeles import Composant
from strategies.tri.strategie_tri import StrategieTri


class TriParNom(StrategieTri):

    def trier(self, produits: list[Composant]) -> list[Composant]:
        return sorted(produits, key=lambda p: p.nom.lower())
