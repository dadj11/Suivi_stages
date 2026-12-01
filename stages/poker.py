from collections import Counter

class Carte:
    def __init__( self ,a,b):
        self.valeur=a
        self.couleur=b
        
def main_poker(main: list[Carte]):
     compteur = Counter(carte.valeur for carte in main)
     print(compteur)
     if 4 in compteur.values():
              return"Carre"
     elif (3 in compteur.values() ) and ( 2 in compteur.values()):
            return"Full"
     elif 3 in compteur.values():
         return"Brelan"
     elif 2 in compteur.values():
         return"Paire"
     else:
         return"carte haute"
     