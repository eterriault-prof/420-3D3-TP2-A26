from modeles.composite import Composite


class Bundle(Composite):

    def __init__(self, id: int, nom: str, description: str,
                 nb_ventes: int, image_url: str, rabais: float = 0.0):
        super().__init__(id, nom, description, nb_ventes, image_url)
        self.rabais = rabais

    def prix_brut(self) -> float:
        return self.prix_enfants() * (1 - self.rabais)
