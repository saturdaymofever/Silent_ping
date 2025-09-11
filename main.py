from player import Player
import function
from menu import submarine

#Déclaration des variable et etat
menu = True
endgame = False
area = (150,150,150)
gamearea = (50,50,50)
torpedoes_amount = 3



#Boucle de Silent Ping
while menu == True:

    function.clear()
    submarine()

    player_coord = function.coordInit(gamearea)
    player_name = input('Player name ?:')

#instance de notre player avec transmition des paramètres 
    player = Player(player_name,player_coord,torpedoes_amount)

    print(player.name)

    menu = False
