from abc import ABC, abstractmethod

from modeles import Composant


class StrategieTri(ABC):

    @abstractmethod
    def trier(self, produits: list[Composant]) -> list[Composant]:
        pass
