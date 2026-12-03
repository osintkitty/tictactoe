#!/usr/bin/env python3

"""
Description   : Jeu de tic tac toe pour deux joueurs avec une interface Tkinter.

Auteurs       : Chris Pinto Quinteros
                Noa Stuber
Date          : 2026-12-03

Version       : 1.0.0
"""

import tkinter as tk
import random

# variables globales : visibles dans toutes les fonctions
# board[0] = case 1, board[8] = case 9, " " = case vide
board = [" ", " ", " ", " ", " ", " ", " ", " ", " "]

player = 1
SYMBOLS = {1: "X", 2: "O"}
game_over = False

WINNING_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]

window = None
cells = []
turn_label = None
entry = None
message_label = None
vs_computer = None


# affiche l'explication du jeu en haut de la fenêtre
def show_rules():
    text = (
        "Bienvenue dans Git Tac Toe !\n"
        "Chaque joueur place son symbole (X ou O) à tour de rôle.\n"
        "Le premier qui aligne 3 symboles (ligne, colonne ou diagonale) gagne.\n"
        "Tape un numéro de case de 1 à 9 puis appuie sur Entrée.\n"
        "Appuie sur Q pour quitter."
    )
    rules_label = tk.Label(window, text=text, justify="left", font=("Arial", 11))
    rules_label.pack(padx=15, pady=10)


# crée les 9 cases de la grille (i // 3 = ligne, i % 3 = colonne)
def create_board():
    frame = tk.Frame(window)
    frame.pack(pady=5)

    for i in range(len(board)):
        cell = tk.Label(frame, width=4, height=2, font=("Arial", 24, "bold"),
                        relief="ridge", borderwidth=2)
        cell.grid(row=i // 3, column=i % 3)
        cells.append(cell)


# met à jour les cases : numéro en gris si vide, sinon X ou O
def show_board():
    for i in range(len(board)):
        if board[i] == " ":
            cells[i].config(text=str(i + 1), fg="gray")
        elif board[i] == "X":
            cells[i].config(text="X", fg="royalblue")
        else:
            cells[i].config(text="O", fg="crimson")


# crée le label qui dit à qui c'est le tour
def create_turn_label():
    global turn_label
    turn_label = tk.Label(window, font=("Arial", 13, "bold"))
    turn_label.pack(pady=5)


# affiche quel joueur doit jouer
def show_turn():
    turn_label.config(text=f"Joueur {player} ({SYMBOLS[player]}) entrez un numéro de case de 1 à 9 :")


# passe du joueur 1 au joueur 2 et inversement
def switch_player():
    # global car on modifie player, sinon Python crée une variable locale
    global player
    if player == 1:
        player = 2
    else:
        player = 1


# crée le champ de saisie et le bouton Valider (Entrée marche aussi)
def create_input():
    global entry
    frame = tk.Frame(window)
    frame.pack(pady=5)

    entry = tk.Entry(frame, width=5, font=("Arial", 16), justify="center")
    entry.pack(side="left", padx=5)
    entry.focus()
    entry.bind("<Return>", read_input)

    button = tk.Button(frame, text="Valider", command=read_input)
    button.pack(side="left", padx=5)


# appelée quand le joueur valide sa saisie
def read_input(event=None):
    text = entry.get()
    entry.delete(0, tk.END)

    if game_over:
        return

    if vs_computer.get() and player == 2:
        return

    position = demande_position(text)
    if position is None:
        return

    show_message(f"Vous avez sélectionné {position + 1}")
    play_move(position)


# crée le label pour les messages et les erreurs
def create_message_label():
    global message_label
    message_label = tk.Label(window, font=("Arial", 11))
    message_label.pack(pady=5)


# affiche un message sous la grille
def show_message(text, color="black"):
    message_label.config(text=text, fg=color)


# vérifie la saisie : retourne l'index de la case (0 à 8), ou None si erreur
def demande_position(text):
    text = text.lstrip()
    text = text.rstrip()

    if not text.isdigit():
        show_message("Erreur : il faut entrer un chiffre de 1 à 9.", "red")
        return None

    # number et position sont locales : elles n'existent que dans cette fonction
    number = int(text)
    if number < 1 or number > 9:
        show_message("Erreur : le numéro doit être entre 1 et 9.", "red")
        return None

    position = number - 1
    if board[position] != " ":
        show_message(f"Erreur : la case {number} est déjà prise.", "red")
        return None

    return position


# place le symbole puis regarde si la partie est finie
def play_move(position):
    board[position] = SYMBOLS[player]
    show_board()

    if check_win(SYMBOLS[player]):
        end_game(f"Bravo ! Le joueur {player} ({SYMBOLS[player]}) a gagné !")
    elif board_full():
        end_game("Match nul !")
    else:
        switch_player()
        show_turn()
        if vs_computer.get() and player == 2:
            window.after(600, computer_move)


# True si symbol est aligné 3 fois (ligne, colonne ou diagonale)
def check_win(symbol):
    for i in range(len(WINNING_LINES)):
        a, b, c = WINNING_LINES[i]
        if board[a] == symbol and board[b] == symbol and board[c] == symbol:
            return True
    return False


# True si toutes les cases sont remplies
def board_full():
    for i in range(len(board)):
        if board[i] == " ":
            return False
    return True


# affiche le résultat et bloque la partie
def end_game(text):
    global game_over
    game_over = True
    turn_label.config(text=text)
    show_message("Partie terminée !")


# crée le label qui explique Q et active la touche
def create_quit_label():
    quit_label = tk.Label(window, text="Appuie sur la touche Q pour quitter le jeu.",
                          font=("Arial", 10, "italic"), fg="gray")
    quit_label.pack(side="bottom", pady=8)

    window.bind("<q>", quit_game)
    window.bind("<Q>", quit_game)


# dit au revoir puis ferme la fenêtre après 0,8 seconde
def quit_game(event=None):
    # sinon un deuxième appui sur Q essaie de fermer une fenêtre déjà fermée
    window.unbind("<q>")
    window.unbind("<Q>")
    show_message("Au revoir !", "royalblue")
    window.after(800, window.destroy)


# crée le bouton Nouvelle partie
def create_restart_button():
    button = tk.Button(window, text="Nouvelle partie", command=new_game)
    button.pack(pady=5)


# vide la grille et recommence avec le joueur 1
def new_game():
    global player, game_over
    for i in range(len(board)):
        board[i] = " "
    player = 1
    game_over = False
    show_board()
    show_turn()
    show_message("Nouvelle partie !")


# crée la case à cocher pour jouer contre l'ordi
def create_computer_option():
    global vs_computer
    vs_computer = tk.BooleanVar(value=False)
    checkbox = tk.Checkbutton(window, text="Jouer contre l'ordi (il joue O)",
                              variable=vs_computer, command=mode_changed)
    checkbox.pack(pady=5)


# appelée quand on coche ou décoche la case de l'ordi
def mode_changed():
    # si on coche pendant le tour du joueur 2, il joue directement
    if vs_computer.get() and player == 2 and not game_over:
        window.after(600, computer_move)


# l'ordi joue une case vide au hasard
def computer_move():
    if game_over or player != 2 or not vs_computer.get():
        return

    empty_cells = []
    for i in range(len(board)):
        if board[i] == " ":
            empty_cells.append(i)

    position = random.choice(empty_cells)
    show_message(f"L'ordi a choisi la case {position + 1}")
    play_move(position)


def main():
    global window
    window = tk.Tk()
    window.title("Git Tac Toe")
    window.resizable(False, False)

    show_rules()
    create_turn_label()
    create_board()
    create_input()
    create_message_label()
    create_restart_button()
    create_computer_option()
    create_quit_label()

    show_board()
    show_turn()

    window.mainloop()


if __name__ == "__main__":
    main()
