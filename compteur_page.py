class CompteurPage:
    

    # Attribut de classe — partagé par toutes les instances
    # Class attribute — shared across all instances
    total_visites = 0

    def __init__(self, url: str):
   
     
        self.url = url
        CompteurPage.total_visites += 1
        self.visites_par_page = 0  # Attribut d’instance — compteur individuel

    def afficher_stats(self) -> str:
       
        return f"Page {self.url} — visites globales : {CompteurPage.total_visites}"

    def enregistrer_lecture(self) -> None:
        
        self.visites_par_page += 1

    def afficher_lectures(self) -> str:
       
        return f"Page {self.url} — lectures individuelles : {self.visites_par_page}"
