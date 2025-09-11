# Silent Ping
_In the depth of the abyss, nobody can hear you ping_

Jeu de sous marin
le but est de trouvé le sous marin adverse et de le detruire en lancant une torpille dans sa direction. Jeu au tour par tour.
Le jeu se deroule dans une grille en 3d

## Deroulement
le joueur choisi une action au debut du tour
- soit se deplacer d'1 a 3 case vers le haut, le bas, la gauche, la droite, en avant ou en arriere
- soit faire un ping
- soit lancer une torpille (dans la limite des stocks disponibles)

### Deplacement
- faire une grille suffisamment grande pour que ca soit difficile d'atteindre le bord. Faire demarrer le joueur et l'ennemie a des positions fixe, d'un bord et d'autre de l'aire de jeu
### Ping
Un ping donne une idée de la position de l'ennemie, mais pas parfaitement. Plus la distance est grande, moins la precision est bonne.
aide: La distance entre deux points P(x1, y1, z1) et Q(x2, y2, z2) = PQ =√[(x2– x1)2+ (y2– y1)2+ (z2– z1)2]

### Tir
le joueur choisit une coordonne sur laquelle tiré. La torpille parcours la distance de coord en coord. A chaque changement de coordonne, elle a une faible chance de devier de sa trajectoire (vers la gauche, la droite, en haut ou en base).

### Action Ennemie
dans un premier temps, l'ennemie a 20% de chance de se déplacer après le tour du joueur.
On peut complexifier en codant une petite intelligence de jeu pour l'ennemie
