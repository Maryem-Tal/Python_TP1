from article import Article

# Instanciation de trois articles
a1 = Article("A001", "Clavier mécanique", 59.90, 10)
a2 = Article("A002", "Souris gaming", 39.50, 15)
a3 = Article("A003", "Écran 24 pouces", 149.00, 7)

articles = [a1, a2, a3]

# Affichage des articles
print("=== Inventaire des articles ===")
for article in articles:
    print(article)

# Calcul de la valeur totale
total = sum(a.valeur_stock() for a in articles)
print(f"\nValeur d’inventaire : {total:.2f} €")

# Exemple d’approvisionnement
a1.approvisionner(5)
print(f"\nAprès approvisionnement : {a1}")
