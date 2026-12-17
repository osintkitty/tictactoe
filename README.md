# Git Tac Toe

Jeu de tic tac toe en ligne de commande, réalisé en binôme avec Git et GitHub.

**Auteurs :** Chris Pinto, Noa Stuber

---

## Partie 7 : Créer une branche

**Combien de branches voyez-vous ? Que signifie l'astérisque `*` ?**

Réponse : Une seule : main. L'astérisque signifie qu'on est actuellement sur la branche main.

**Que vous indique maintenant la première ligne de `git status` ?**

Réponse : On branch victoire. On est maintenant sur la branche victoire et plus sur main.

---

## Partie 9 : Pousser la branche sur GitHub

**Où se trouvent les étiquettes `main`, `origin/main` et `victoire` ? Combien de commits la branche `victoire` a-t-elle d'avance sur `main` ?**

Réponse : main et origin/main sont toutes les deux sur le commit b2a0b70. victoire est sur ecf6b63. La branche a 2 commits d'avance.

**Pourquoi Git refuse-t-il le `git push` ?**

Réponse : La branche victoire existe seulement en local. Git ne sait pas où envoyer les commits, car aucune branche distante ne lui est associée.

**Sur la page principale du dépôt, `tictactoe.py` contient-il les conditions de victoire ? Pourquoi ?**

Réponse : Non, car les conditions de victoire ont été faites sur la branche victoire et pas sur main. La page principale affiche main.

---

## Partie 10 : Créer la Pull Request

**Combien de commits contient la PR ?**

Réponse : Il y a 2 commits.

**Dans Files changed, que signifient les lignes en vert et en rouge ?**

Réponse : En vert, ce sont les lignes ajoutées. En rouge, les lignes supprimées ou remplacées.

---

## Partie 11 : Relecture et merge de la Pull Request

**Dans la liste de `git branch -a`, quelle différence entre `victoire` et `origin/victoire` ?**

Réponse : victoire est la branche locale, sur notre PC. origin/victoire est la copie de la branche qui est sur GitHub, récupérée avec git fetch (elle s'affiche en rouge). Avant le git switch victoire, seule origin/victoire existait.

**Après la correction, que constatez-vous sur la PR ? Avez-vous dû créer une nouvelle PR ?**

Réponse : Il y a un nouveau commit. On est passés de 2 à 3 commits sur cette branche. Pas besoin de créer une nouvelle PR, car elle suit déjà la branche victoire : elle a vu le nouveau commit automatiquement.

**Après le merge, le fichier `tictactoe.py` de `main` contient-il les conditions de victoire ?**

Réponse : Oui, le merge a fusionné victoire dans main. Les commits de victoire sont donc présents sur main, et on voit verifie_victoire dans le fichier sur GitHub.

---

## Partie 12 : Affiner la détection du match nul

**Combien de cases `grille_pleine` parcourt-elle à chaque appel ? Combien de fois est-elle appelée pendant une partie ?**

Réponse : Elle parcourt jusqu'à 9 cases, car elle s'arrête dès qu'elle trouve une case vide. Elle est appelée après chaque coup qui n'est pas gagnant, donc jusqu'à 9 fois par partie.

**Combien de coups au maximum peut durer une partie de tic tac toe ?**

Réponse : 9 coups, un par case.

**Le programme sait-il déjà combien de coups ont été joués ? Sinon, comment pourrait-il le savoir sans parcourir la grille ?**

Réponse : Non, aucune variable ne compte les coups. On peut ajouter un compteur qui commence à 0 et augmente de 1 à chaque coup valide.

**A-t-on encore besoin de `grille_pleine()` si on connaît le nombre de coups joués ?**

Réponse : Non. Si le compteur arrive à 9, la grille est forcément pleine.

**Notre raisonnement pour le refactoring**

Réponse : On remplace grille_pleine() par un compteur move_count. Au lieu de parcourir la grille après chaque coup, on compare juste le compteur à 9. On teste toujours la victoire avant le match nul. Une victoire au 9eme coup reste une victoire. Le joueur voit exactement la même chose qu'avant.

---

## Partie 13 : Affiner la vérification de la victoire
 
**Combien de lignes fait `verifie_victoire` ? Y a-t-il des morceaux de code presque identiques répétés ?**
 
Réponse : Elle fait 21 lignes. Oui, le même bloc "if ... == symbol and ... == symbol and ... == symbol: return True" est répété 8 fois. Seuls les numéros des cases changent.
 
**Combien d'alignements gagnants existe-t-il sur une grille 3 × 3 ? (avec les numéros des cases, ex. 1-2-3)**
 
Réponse : Il y en a 8. Les lignes : 1-2-3, 4-5-6, 7-8-9. Les colonnes : 1-4-7, 2-5-8, 3-6-9. Les diagonales : 1-5-9, 3-5-7.
 
**Après un coup, tous les alignements peuvent-ils avoir changé ? Lesquels vérifier si on vient de jouer la case 5 ? La case 1 ? La case 2 ?**
 
Réponse : Non, seulement ceux qui passent par la case jouée. Case 5 : 4-5-6, 2-5-8, 1-5-9, 3-5-7. Case 1 : 1-2-3, 1-4-7, 1-5-9. Case 2 : 1-2-3, 2-5-8.
 
**Faut-il vérifier les alignements pour les deux joueurs, ou seulement pour celui qui vient de jouer ?**
 
Réponse : Seulement pour celui qui vient de jouer. Les symboles de l'autre joueur n'ont pas bougé, et s'il avait aligné 3 symboles, la partie serait déjà finie.
 
**Quelle que soit la case jouée, combien d'alignements faut-il vérifier au maximum après un coup ?**
 
Réponse : 4 au maximum, quand on joue la case du centre. Un coin en a 3 et une arête en a 2.
 
**Notre raisonnement pour le refactoring**
 
Réponse : On écrit les 8 alignements une seule fois dans une liste WINNING_LINES. On donne la case jouée à verifie_victoire, et la boucle ne vérifie que les alignements qui contiennent cette case, donc 4 au maximum au lieu de 8. On vérifie seulement le symbole du joueur qui vient de jouer. Le code est plus court, sans répétition, et le joueur voit exactement la même chose qu'avant.
 