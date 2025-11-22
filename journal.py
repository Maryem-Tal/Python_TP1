from datetime import datetime

class JournalTaches:
    

    def __enter__(self):
        # Ouvre le fichier en mode ajout (append)
        self._fichier = open("journal.txt", "a", encoding="utf-8")
        return self

    def enregistrer(self, tache: str) -> None:
       
        horodatage = datetime.now().isoformat()
        self._fichier.write(f"{horodatage} — {tache}\n")

    def __exit__(self, exc_type, exc, tb):
        # Ferme le fichier automatiquement à la sortie du bloc with
        self._fichier.close()

    @classmethod
    def lire(cls) -> None:
       
        try:
            with open("journal.txt", "r", encoding="utf-8") as f:
                lignes = f.readlines()
            for ligne in reversed(lignes):
                print(ligne.strip())
        except FileNotFoundError:
            print("Le fichier journal.txt n'existe pas encore.")
