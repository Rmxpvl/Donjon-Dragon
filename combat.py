#!/usr/bin/env python3
import random

def lancer_joueur():
    print("Le joueur lance le dé !")
    resultat = random.randint(1, 10)
    print(f"Le joueur a obtenu : {resultat}")

if __name__ == "__main__":
    lancer_joueur()