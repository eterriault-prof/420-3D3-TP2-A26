from models.PatronComposite.composite import Composite


class Bundle(Composite):

    def __init__(self, id: int, nom: str, description: str, prix: float,
                 nb_ventes: int, image_url: str, rabais: float = 0.0):
        super().__init__(id, nom, description, prix, nb_ventes, image_url)
        self.rabais = rabais

    def prix_total(self) -> float:
        total = sum(enfant.prix_total() for enfant in self.enfants)
        return round(total * (1 - self.rabais), 2)

    def nb_items(self) -> int:
        return sum(enfant.nb_items() for enfant in self.enfants)

    def est_bundle(self) -> bool:
        return True