#!/usr/bin/env python3
"""
Description : Projet à deux d'un morpion en utilisant git
Auteurs : Chris Pinto
          Noa Stuber
Date : 2026-12-10
Version : 0.2.0
"""

# Pseudo-code :
# 1. Afficher le principe du jeu (2 joueurs)
# 2. Afficher la grille
# 3. Demander au joueur 1 (ou 2) une case de 1 à 9
#    - l'entrée doit être un chiffre de 1 à 9
#    - la case doit être vide
#    sinon : message d'erreur et on redemande
# 4. Tester s'il y a un gagnant
#    - oui : afficher la grille et arrêter
#    - non : toutes les cases sont remplies ?
#        - non : changer de joueur et revenir au point 2
#        - oui : afficher "Match nul" et arrêter

grid = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]


def show_rules():
    print("=== TIC TAC TOE ===\n"
          "Le joueur 1 joue les X, le joueur 2 joue les O.\n"
          "Chacun son tour, choisissez une case de 1 à 9.\n"
          "Le premier qui aligne 3 symboles gagne !\n")


def show_grid():
    line = "+---+---+---+"
    print(f"{line}\n"
          f"| {grid[0]} | {grid[1]} | {grid[2]} |\n"
          f"{line}\n"
          f"| {grid[3]} | {grid[4]} | {grid[5]} |\n"
          f"{line}\n"
          f"| {grid[6]} | {grid[7]} | {grid[8]} |\n"
          f"{line}\n")


def demande_position(player):
    while True:
        entry = input(f"Joueur {player} entrez un numéro de case de 1 à 9: ")
        entry = entry.lstrip()
        entry = entry.rstrip()

        if entry not in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
            print("Erreur : entrez un chiffre de 1 à 9.")
        elif grid[int(entry) - 1] == "X" or grid[int(entry) - 1] == "O":
            print("Erreur : cette case est déjà prise.")
        else:
            return int(entry)


LINES_BY_CELL = [

    [[1, 2, 3], [1, 4, 7], [1, 5, 9]],             # case 1 : coin

    [[1, 2, 3], [2, 5, 8]],                        # case 2 : arête

    [[1, 2, 3], [3, 6, 9], [3, 5, 7]],             # case 3 : coin

    [[4, 5, 6], [1, 4, 7]],                        # case 4 : arête

    [[4, 5, 6], [2, 5, 8], [1, 5, 9], [3, 5, 7]],  # case 5 : centre

    [[4, 5, 6], [3, 6, 9]],                        # case 6 : arête

    [[7, 8, 9], [1, 4, 7], [3, 5, 7]],             # case 7 : coin

    [[7, 8, 9], [2, 5, 8]],                        # case 8 : arête

    [[7, 8, 9], [3, 6, 9], [1, 5, 9]],             # case 9 : coin

]
 
 
def verifie_victoire(symbol, position):

    for line in LINES_BY_CELL[position - 1]:

        if grid[line[0] - 1] == symbol and grid[line[1] - 1] == symbol and grid[line[2] - 1] == symbol:

            return True

    return False


def main():
    move_count = 0
    show_rules()

    while True:
        if move_count % 2 == 0:
            player = 1
            symbol = "X"
        else:
            player = 2
            symbol = "O"

        show_grid()
        position = demande_position(player)
        print(f"Vous avez sélectionné {position}")
        grid[position - 1] = symbol
        move_count = move_count + 1

        if verifie_victoire(symbol, position):
            show_grid()
            print(f"Le joueur {player} a gagné !")
            break

        if move_count == 9:
            show_grid()
            print("Match nul")
            break


if __name__ == "__main__":
    main()