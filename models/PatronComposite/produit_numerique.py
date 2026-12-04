from models.PatronComposite.feuille import Feuille


class ProduitNumerique(Feuille):

    def prix_total(self) -> float:
        return self.prix

    def nb_items(self) -> int:
        return 1

    def est_bundle(self) -> bool:
        return False