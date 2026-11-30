from strategies.strategie_tri import StrategieTri

class TriNom(StrategieTri):

    def trier(self, produits: list) -> list:
        return sorted(produits, key=lambda p: p.nom.lower())