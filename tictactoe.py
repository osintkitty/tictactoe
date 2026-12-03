#!/usr/bin/env python3

"""
Description   : Jeu de tic tac toe pour deux joueurs avec une interface Tkinter.

Auteurs       : Chris Pinto Quinteros
                Noa Stuber
Date          : 2026-12-03
"""

import tkinter as tk

# variables globales : visibles dans toutes les fonctions
# board[0] = case 1, board[8] = case 9, " " = case vide
board = [" ", " ", " ", " ", " ", " ", " ", " ", " "]

window = None
cells = []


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


def main():
    global window
    window = tk.Tk()
    window.title("Git Tac Toe")
    window.resizable(False, False)

    show_rules()
    create_board()

    show_board()

    window.mainloop()


if __name__ == "__main__":
    main()