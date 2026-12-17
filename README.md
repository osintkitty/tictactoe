# Git Tac Toe

Jeu de tic tac toe en ligne de commande, réalisé en binôme avec Git et GitHub.

**Auteurs :** Chris Pinto, Noa Stuber

---

## Partie 7 : Créer une branche

**Combien de branches voyez-vous ? Que signifie l'astérisque `*` ?**

Réponse : Qu'une seul: main. L'astérisque signifie qu'on est actuellement dans la branche main.

**Que vous indique maintenant la première ligne de `git status` ?**

Réponse : On branch victoire

---

## Partie 9 : Pousser la branche sur GitHub

**Où se trouvent les étiquettes `main`, `origin/main` et `victoire` ? Combien de commits la branche `victoire` a-t-elle d'avance sur `main` ?**

Réponse : main et origin/main sont tous les deux sur "b2a0b70". victoire est sur ecf6b63, la branche a 2 commits d'avance.

**Pourquoi Git refuse-t-il le `git push` ?**

Réponse : La branche victoire est seulement disponible en local. Git ne sait pas où envoyer les commits car aucune branche distante ne lui est associé.

**Sur la page principale du dépôt, `tictactoe.py` contient-il les conditions de victoire ? Pourquoi ?**

Réponse : Nom car les conditions de victoire ont été faites sur la branche "victoire" et non "main"

---

## Partie 10 : Créer la Pull Request

**Combien de commits contient la PR ?**

Réponse : Il y a 2 commits

**Dans Files changed, que signifient les lignes en vert et en rouge ?**

Réponse : En vert ce sont les lignes ajoutées, en rouge les lignes supprimées ou remplacées.

---

## Partie 11 : Relecture et merge de la Pull Request

**Dans la liste de `git branch -a`, quelle différence entre `victoire` et `origin/victoire` ?**

Réponse : origin/victoire est la copie de la branche qui est sur Github. victoire c'est la branche local

**Après la correction, que constatez-vous sur la PR ? Avez-vous dû créer une nouvelle PR ?**

Réponse : Il y a un nouveau commit. On est passer de 2 à 3 commits sur cette brnahce. Pas besoin de crée une nouvelle PR car elle suit deja la branche victoire. Elle a vu le nouveau commit automatiquement.

**Après le merge, le fichier `tictactoe.py` de `main` contient-il les conditions de victoire ?**

Réponse : Oui, merge va les fusionner. Les commits de victoire sont donc présents sur main.

---

## Partie 12 : Affiner la détection du match nul

**Combien de cases `grille_pleine` parcourt-elle à chaque appel ? Combien de fois est-elle appelée pendant une partie ?**

Réponse : Jusqu'à 9 cases et elle s'arrete dès qu'lle trouve une case vide. Plus la grille est rempli, plus la fonction va en parcourir.

**Combien de coups au maximum peut durer une partie de tic tac toe ?**

Réponse : Après chaque coup où personne gagne, donc jusuq'à 9 fois

**Le programme sait-il déjà combien de coups ont été joués ? Sinon, comment pourrait-il le savoir sans parcourir la grille ?**

Réponse : Non, aucune variable ne les comptes. On pourrait ajouter un compteur qui commence de 0 et qui augmente de 1à chaque coup valide, 

**A-t-on encore besoin de `grille_pleine()` si on connaît le nombre de coups joués ?**

Réponse : Non on en a pas besoin wlh

**Notre raisonnement pour le refactoring**

Réponse :

---

## Partie 13 : Affiner la vérification de la victoire

**Combien de lignes fait `verifie_victoire` ? Y a-t-il des morceaux de code presque identiques répétés ?**

Réponse :

**Combien d'alignements gagnants existe-t-il sur une grille 3 × 3 ? (avec les numéros des cases, ex. 1-2-3)**

Réponse :

**Après un coup, tous les alignements peuvent-ils avoir changé ? Lesquels vérifier si on vient de jouer la case 5 ? La case 1 ? La case 2 ?**

Réponse :

**Faut-il vérifier les alignements pour les deux joueurs, ou seulement pour celui qui vient de jouer ?**

Réponse :

**Quelle que soit la case jouée, combien d'alignements faut-il vérifier au maximum après un coup ?**

Réponse :

**Notre raisonnement pour le refactoring**

Réponse :