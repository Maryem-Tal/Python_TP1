from contact import Contact

class Carnet:
   

    def __init__(self):
        # Liste privée des contacts
        self._contacts = []

    def ajouter(self, contact: Contact) -> None:
       
        self._contacts.append(contact)

    def recherche(self, fragment: str) -> list[Contact]:
        
        fragment_lower = fragment.lower()
        return [c for c in self._contacts if fragment_lower in c.nom.lower()]

    def afficher_tous(self) -> None:
        
        for c in self._contacts:
            print(c)

    @property
    def nombre_contacts(self) -> int:
       
        return len(self._contacts)
