#!/usr/bin/env python3

"""
Description   : Jeu de tic tac toe pour deux joueurs avec une interface Tkinter.

Auteurs       : Chris Pinto Quinteros
                Noa Stuber
Date          : 2026-12-03
"""

import tkinter as tk

window = None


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


def main():
    global window
    window = tk.Tk()
    window.title("Git Tac Toe")
    window.resizable(False, False)

    show_rules()

    window.mainloop()


if __name__ == "__main__":
    main()
