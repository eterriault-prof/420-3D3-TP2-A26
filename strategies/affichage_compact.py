from strategies.strategie_affichage import StrategieAffichage

class AffichageCompact(StrategieAffichage):

    def afficher(self, produits: list) -> list[dict]:
        resultat = []
        for p in produits:
            resultat.append({
                "id": p.id,
                "nom": p.nom,
                "prix_total": p.prix_total(),
                "image_url": p.image_url,
                "est_bundle": p.est_bundle(),
                })
            
        return resultat