from strategies.strategie_tri import StrategieTri

class TriPrix(StrategieTri):

    def trier(self, produits: list) -> list:
        return sorted(produits, key=lambda p: p.prix_total())