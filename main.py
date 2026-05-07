#!/usr/bin/env python3
import combat
import actions
import data


INTRO = """
========================================
  LE DONJON DE PENN AR BED
  (Le bout du monde... et du tonneau)
========================================

Nous sommes un samedi soir a Quimper.
Tu as bu BEAUCOUP trop de cidre au fest-noz.
Ton pote Yannick t'a parie que t'osais pas
entrer dans les ruines du vieux manoir du bourg.

T'as accepte. Evidemment.

Te voila dans un donjon breton, bourre comme
un coing, avec juste ton courage et une galette
froide dans la poche.

EN AVANT MOUSSAILLON !
"""

SALLES = [
    "une cave a cidre hantee",
    "la chambre du druide alcoolique",
    "les cuisines maudites de Tante Madeleine",
    "le cellier du Baron Pommeau",
    "la salle du fest-noz des morts-vivants",
    "le grenier aux crêpes diaboliques",
]


def main():
    print(INTRO)
    nom = input("Quel est le nom de ce courageux (ou stupide) Breton ? ")
    print(f"\nAh, {nom} ! Que la Bretagne te garde... si elle peut.")

    # Le heros est un dictionnaire (voir data.py)
    # TODO: initialiser heros avec data.creer_heros(nom) ou similaire
    heros = {"nom": nom, "pv": 3, "pieces": 0}

    # Boucle principale du donjon
    while heros["pv"] > 0:
        import random
        salle = random.choice(SALLES)
        print(f"\n--- Tu entres dans {salle} ---")

        # 1. Combat automatique (D10)
        # TODO: appeler combat.lancer_combat() ou similaire
        # recuperer victoire (True/False)
        victoire = False  # remplacer par l'appel reel

        if victoire:
            # TODO: ajouter des pieces au butin (random ?)
            actions.afficher_statut(heros)

            # 2. Choix du joueur apres victoire
            choix = actions.choisir_action()

            if choix == "continuer":
                pass  # la boucle repart toute seule
            elif choix == "fouiller":
                vivant = actions.fouiller(heros)
                if not vivant:
                    actions.game_over()
            elif choix == "arreter":
                actions.victoire_finale(heros)
                break

        else:
            # Defaite : perdre 1 PV
            heros["pv"] -= 1
            print("Le monstre t'a eu... probablement parce que tu voyais double.")
            print(f"PV restants : {heros['pv']} (tiens bon, {heros['nom']} !)")

            if heros["pv"] <= 0:
                actions.game_over()


if __name__ == "__main__":
    main()
