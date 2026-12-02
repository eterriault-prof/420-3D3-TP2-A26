from modeles import Composant
from strategies.tri.strategie_tri import StrategieTri


class TriParPopularite(StrategieTri):

    def trier(self, produits: list[Composant]) -> list[Composant]:
        return sorted(produits, key=lambda p: p.nb_ventes, reverse=True)
