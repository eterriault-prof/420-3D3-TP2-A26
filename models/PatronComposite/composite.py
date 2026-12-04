from abc import ABC
from models.PatronComposite.composant import Composant


class Composite(Composant, ABC):
    
    def __init__(self, id: int, nom: str, description: str, prix: float,
                 nb_ventes: int, image_url: str):
        super().__init__(id, nom, description, prix, nb_ventes, image_url)
        self.enfants: list[Composant] = []

    def ajouter(self, enfant: Composant) -> None:
        self.enfants.append(enfant)

    def retirer(self, enfant: Composant) -> None:
        if enfant in self.enfants:
            self.enfants.remove(enfant)