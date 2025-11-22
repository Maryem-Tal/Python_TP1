from cercle import Cercle
from math import pi

# Création d'un cercle de rayon 3
c = Cercle(3)

# Test des propriétés
print("Périmètre :", c.perimetre)   # 2πr
print("Surface :", c.surface)       # πr²

# Test de la validation
try:
    c.rayon = -5
except ValueError as e:
    print("Erreur capturée :", e)

# Test de la méthode agrandir
c.agrandir(50)  # augmente le rayon de 50 %
print("Nouveau rayon :", c.rayon)
print("Nouveau périmètre :", c.perimetre)
print("Nouvelle surface :", c.surface)
