import function

#Déclaration des variable et etat
menu = True
endgame = False
area = [(150,150,150)]
gamearea = [(50,50,50)]




#Boucle de Silent Ping
while menu == True:

    function.clear()
    function.submarine()
    function.coordInit(gamearea)
    function.coordInitEnemy(gamearea)

    playerName = input('Player name ?:')

    while endgame == False:
        print('Hello world')