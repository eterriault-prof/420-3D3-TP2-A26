from modeles.feuille import Feuille


class ProduitNumerique(Feuille):

    def __init__(self, id: int, nom: str, description: str, prix: float,
                 nb_ventes: int, image_url: str):
        super().__init__(id, nom, description, nb_ventes, image_url)
        self.prix = prix

    def prix_brut(self) -> float:
        return self.prix
