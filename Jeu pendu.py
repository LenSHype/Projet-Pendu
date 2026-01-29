# Créé par ordi2330974, le 04/09/2025 en Python 3.7

from random import choice
import unicodedata


def choix_mot(liste_francais_modifiee):
    """
    Choisit aléatoirement un mot à partir d’un fichier.
    """
    with open(liste_francais_modifiee, 'r', encoding='utf8') as file:
        mot = choice([m.strip() for m in file if m.strip()])
    return mot


def formate_mot(mot: str) -> str:
    """
    Supprime les accents et met en majuscule le mot.
    """
    nfkd_form = unicodedata.normalize('NFKD', mot)
    sans_accent = "".join([c for c in nfkd_form if not unicodedata.combining(c)])
    return sans_accent.upper()


def genere_tirets(mot_a_trouver: str, lettres_utilisees: str) -> str:
    """
    Affiche le mot partiellement deviné avec des underscores pour les lettres non encore trouvées.
    """
    resultat = ""
    for c in mot_a_trouver:
        if c == "-":
            resultat += "- "
        elif c.upper() in lettres_utilisees.upper():
            resultat += c + " "
        else:
            resultat += "_ "
    return resultat


def compte_restantes(mot_a_trouver: str, lettres_utilisees: str) -> int:
    """
    Compte les lettres du mot non encore trouvées.
    """
    return sum(1 for c in mot_a_trouver if c != "-" and c.upper() not in lettres_utilisees.upper())


def affiche_pendu(mot_a_trouver: str, lettres_utilisees: str, nb_echecs: int) -> None:
    """
    Affiche l’état actuel du pendu et du mot à deviner.
    """
    dessins = [
        """
          +---+
          |   |
              |
              |
              |
              |
        =========
        """,
        """
          +---+
          |   |
          O   |
              |
              |
              |
        =========
        """,
        """
          +---+
          |   |
          O   |
          |   |
              |
              |
        =========
        """,
        """
          +---+
          |   |
          O   |
         /|   |
              |
              |
        =========
        """,
        """
          +---+
          |   |
          O   |
         /|\\  |
              |
              |
        =========
        """,
        """
          +---+
          |   |
          O   |
         /|\\  |
         /    |
              |
        =========
        """,
        """
          +---+
          |   |
          O   |
         /|\\  |
         / \\  |
              |
        =========
        """
    ]
    print(dessins[min(nb_echecs, 6)])
    print(genere_tirets(mot_a_trouver, lettres_utilisees))
    print("Lettres utilisées :", " ".join(sorted(lettres_utilisees)))


def demande_joueur_lettre() -> str:
    """
    Demande une lettre au joueur.
    """
    while True:
        lettre = input("Propose une lettre : ").strip().upper()
        if len(lettre) == 1 and lettre.isalpha():
            return lettre
        print("Erreur : entre une seule lettre non accentuée.")


def une_manche() -> None:
    """
    Lance une manche du jeu.
    """
    mot = formate_mot(choix_mot("liste_francais_modifiee.txt"))
    lettres_utilisees = ""
    nb_echecs = 0
    max_echecs = 6

    while nb_echecs < max_echecs and compte_restantes(mot, lettres_utilisees) > 0:
        affiche_pendu(mot, lettres_utilisees, nb_echecs)
        lettre = demande_joueur_lettre()
        if lettre in lettres_utilisees:
            print("Tu as déjà essayé cette lettre.")
            continue
        lettres_utilisees += lettre
        if lettre not in mot:
            nb_echecs += 1

    affiche_pendu(mot, lettres_utilisees, nb_echecs)
    if compte_restantes(mot, lettres_utilisees) == 0:
        print("Bravo ! Tu as trouvé le mot :", mot)
    else:
        print("Perdu ! Le mot était :", mot)


def presentation() -> None:
    """
    Affiche le titre du jeu.
    """
    print("""
##############################################
#                                            #
#                Jeu du Pendu                #
#                                            #
##############################################
""")


def main() -> None:
    """
    Fonction principale qui gère les manches successives.
    """
    while True:
        presentation()
        une_manche()
        rep = input("Voulez-vous rejouer ? (o/n) ")
        if rep.lower() not in ['o', 'oui', 'y', 'yes']:
            break
    print("Au revoir !")


if __name__ == "__main__":
    main()
