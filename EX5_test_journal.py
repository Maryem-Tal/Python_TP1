from journal import JournalTaches
from time import sleep

# Utilisation du context manager
with JournalTaches() as journal:
    journal.enregistrer("Préparer la réunion du projet X")
    sleep(1)
    journal.enregistrer("Faire la revue de code")
    sleep(1)
    journal.enregistrer("Envoyer le rapport hebdomadaire")

print("\n=== Historique (ordre inverse) ===")
JournalTaches.lire()
