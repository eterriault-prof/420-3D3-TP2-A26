from modeles.composant import Composant


class Feuille(Composant):

    def nb_items(self) -> int:
        return 1

    def est_bundle(self) -> bool:
        return False
