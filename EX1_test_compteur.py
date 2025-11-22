from compteur_page import CompteurPage

# Création de 3 pages
p1 = CompteurPage("https://example.com/")
p2 = CompteurPage("https://example.com/blog")
p3 = CompteurPage("https://example.com/contact")

# Affichage des statistiques globales
print("=== Statistiques globales ===")
for p in (p1, p2, p3):
    print(p.afficher_stats())

# Simuler des lectures individuelles
p1.enregistrer_lecture()
p1.enregistrer_lecture()
p2.enregistrer_lecture()

# Affichage des lectures individuelles
print("\n=== Lectures individuelles ===")
for p in (p1, p2, p3):
    print(p.afficher_lectures())
