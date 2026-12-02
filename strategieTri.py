from abc import ABC, abstractmethod


class StrategieTri(ABC):
    @abstractmethod
    def trier(self, produits):
        pass


class StrategieTriParNom(StrategieTri):
    def trier(self, produits):
        return sorted(produits, key=lambda produit: produit.nom.lower())


class StrategieTriParPrix(StrategieTri):
    def trier(self, produits):
        return sorted(produits, key=lambda produit: produit.prix_total())


class StrategieTriParPopularite(StrategieTri):
    def trier(self, produits):
        return sorted(produits, key=lambda produit: produit.nb_ventes, reverse=True)

