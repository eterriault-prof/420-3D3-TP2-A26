from abc import ABC, abstractmethod

from modeles import Composant


class StrategieAffichage(ABC):

    @abstractmethod
    def formater(self, produit: Composant) -> dict:
        pass

    def donnees_communes(self, produit: Composant) -> dict:
        return {
            "id": produit.id,
            "nom": produit.nom,
            "prix_total": produit.prix_total(),
            "image_url": produit.image_url,
            "est_bundle": produit.est_bundle(),
        }
