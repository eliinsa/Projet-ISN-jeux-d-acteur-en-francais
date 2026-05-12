

from Acteur import Acteur
from Film import Film 

class Graphe:
    
    def __init__(self):
        a=Acteur()
        f=Film()
        self.dico_acteur=a.dico_acteur
        self.dico_film=f.film_acteurs
        
    def plus_court_chemin(self,depart,arrivee):
        """
        Calcule le plus court chemin entre deux acteurs dans le graphe des acteurs de la classe Acteur.
        La recherche est effectuée à l'aide d'un parcours en largeur (BFS).

        Paramètres
        ----------
        depart : str
            Nom de l'acteur de départ.
        arrivee : str
            Nom de l'acteur d'arrivée.
    
        Retour
        ------
        list : [str] ou None
            - Une liste ordonnée des acteurs représentant le plus court chemin
              entre 'depart' et 'arrivee' (inclus).
            - None si aucun chemin n'existe ou si un des acteurs est absent du graphe.

        """
        
        if depart == arrivee:
            return [depart]
    
        parent = {depart: []}
        q = [depart]
    
        while q:
            u = q.pop(0)
    
            for v in self.dico_acteur.get(u, []):
                if v not in parent:
                    parent[v] = parent[u] + [u]
                    q.append(v)
    
                    if v == arrivee:
                        return parent[v] + [v]
    
        return None # si y'a pas de chemin ou le nom rentrer n'éxiste pas 

    
    def film_commun(self,depart,arrivee):
        film_comun={}
        chemin=self.plus_court_chemin(depart,arrivee)
        for i in range(len(chemin)-1):
            for (c,v) in self.dico_film.items():
                l_acteur= v["acteurs"]
                if chemin[i] and chemin[i+1] in l_acteur:
                    film_comun[i]="{chemin[i]} et {chemin[i+1]} on joué dans {c}"
        return film_comun










