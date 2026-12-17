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


def verifie_victoire(symbol):
    # Lignes
    if grid[0] == symbol and grid[1] == symbol and grid[2] == symbol:
        return True
    if grid[3] == symbol and grid[4] == symbol and grid[5] == symbol:
        return True
    if grid[6] == symbol and grid[7] == symbol and grid[8] == symbol:
        return True
    # Colonnes
    if grid[0] == symbol and grid[3] == symbol and grid[6] == symbol:
        return True
    if grid[1] == symbol and grid[4] == symbol and grid[7] == symbol:
        return True
    if grid[2] == symbol and grid[5] == symbol and grid[8] == symbol:
        return True
    # Diagonales
    if grid[0] == symbol and grid[4] == symbol and grid[8] == symbol:
        return True
    if grid[2] == symbol and grid[4] == symbol and grid[6] == symbol:
        return True
    return False


def grille_pleine():
    for cell in grid:
        if cell != "X" and cell != "O":
            return False
    return True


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

        if verifie_victoire(symbol):
            show_grid()
            print(f"Le joueur {player} a gagné !")
            break

        if move_count == 9:
            show_grid()
            print("Match nul")
            break


if __name__ == "__main__":
    main()