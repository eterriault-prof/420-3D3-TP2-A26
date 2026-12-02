from abc import ABC, abstractmethod
from catalogue import Bundle


class StrategieAffichage(ABC):
    @abstractmethod
    def afficher(self, produits ):
        pass


class StrategieAffichageCompact(StrategieAffichage):
    def afficher(self, produits):
        resultat = []
        for produit in produits:
            resultat.append({
                "id": produit.id,
                "nom": produit.nom,
                "prix_total": produit.prix_total(),
                "image_url": produit.image_url,
                "est_bundle": produit.est_bundle(),
            })
        return resultat


class StrategieAffichageDetaille(StrategieAffichage):
    def afficher(self, produits):

        resultat = []

        for produit in produits:
            donnees: dict[str, object] = {
                "id": produit.id,
                "nom": produit.nom,
                "prix_total": produit.prix_total(),
                "image_url": produit.image_url,
                "description": produit.description,
                "nb_ventes": produit.nb_ventes,
                "est_bundle": produit.est_bundle(),
            }
            if isinstance(produit, Bundle):
                donnees["nb_items"] = produit.nb_items()
            resultat.append(donnees)
        return resultat
