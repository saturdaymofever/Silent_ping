import constant
from player import Player
import coord
from menu import submarine
import display

#Déclaration des variable et etat
menu = True
endgame = False

#Boucle de Silent Ping
while menu == True:

    display.clear()
    submarine()

    player_coord = coord.coordInit(constant.gamearea)
    player_name = input('Player name ?:')

#instance de notre player avec transmition des paramètres

    player = Player(player_name, player_coord, constant.torpedoes_amount)

    print(player.name)

    menu = False
