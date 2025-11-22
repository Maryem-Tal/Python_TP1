from math import pi

class Cercle:
   

    def __init__(self, rayon: float):
        # Attribut privé
        if rayon <= 0:
            raise ValueError("Le rayon doit être strictement positif.")
        self._rayon = rayon

    @property
    def rayon(self) -> float:
       
        return self._rayon

    @rayon.setter
    def rayon(self, valeur: float) -> None:
        
        if valeur <= 0:
            raise ValueError("Le rayon doit être strictement positif.")
        self._rayon = valeur

    @property
    def perimetre(self) -> float:
        
        return 2 * pi * self._rayon

    @property
    def surface(self) -> float:
        
        return pi * (self._rayon ** 2)

    def agrandir(self, pourcentage: float) -> None:
      
        if pourcentage <= 0:
            raise ValueError("Le pourcentage doit être positif.")
        self._rayon *= (1 + pourcentage / 100)
