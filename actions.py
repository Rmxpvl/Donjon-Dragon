#!/usr/bin/env python3
import sys
import data


def afficher_statut(heros):
    """Affiche les PV et le butin actuel du héros."""
    # TODO: print les infos du dictionnaire heros
    # ex: heros["pv"], heros["pieces"]
    pass


MONSTRES = [
    "un fantome de marin breton completement soul",
    "une vieille dame en coiffe qui brandit une crêpe",
    "un korrigane ivre qui chante du Alan Stivell",
    "un loup-garou qui sent le cidre bouche",
    "le spectre du recteur du village (sobre, le monstre)",
]


def choisir_action():
    """Demande au joueur ce qu'il veut faire après une victoire.

    Retourne : "continuer", "fouiller" ou "arreter"
    """
    print("\nVictoire ! Qu'est-ce que tu fais maintenant ?")
    print("1. Continuer (t'enfoncer encore plus dans le donjon)")
    print("2. Fouiller (chercher du butin... ou des ennuis)")
    print("3. S'arreter (rentrer a Quimper avant que ca empire)")

    choix = input("> ")

    # TODO: transformer choix en action avec if/elif/else
    # si choix invalide, redemander (boucle while ?)
    pass


def fouiller(heros):
    """Fouille la salle : butin ou piege.

    Modifie heros["pieces"] ou heros["pv"] selon le resultat.
    Retourne True si le heros est encore vivant, False sinon.
    """
    # TODO: tirage aleatoire (random ?)
    # 50% chance de trouver des pieces (random.randint ?)
    # 50% chance de piege : perdre 1 PV
    pass


def calculer_score(heros):
    """Retourne le score final : pieces * pv restants."""
    # TODO: une seule ligne de calcul
    pass


def game_over():
    """Affiche le message de defaite et quitte."""
    print("\n=== GAME OVER ===")
    print("Tu t'effondres sur le sol du donjon.")
    print("On retrouvera ton corps trois jours plus tard.")
    print("Yannick a gagne son pari. Tout votre butin est perdu.")
    sys.exit(0)


def victoire_finale(heros):
    """Affiche le score final quand le joueur s'arrete."""
    score = calculer_score(heros)
    print(f"\n=== {heros['nom']} RESSORT DU DONJON ===")
    print("Tu titube vers la sortie, hagard mais vivant.")
    print("Yannick t'attend dehors avec une biere fraiche.")
    # TODO: afficher pieces, pv restants, et score final
    pass
