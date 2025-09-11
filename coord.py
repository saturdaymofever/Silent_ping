import random

def coordInit(gamearea):
    #initialisation des coordonnées, on les sépare de 50 unité sur l'axe x
    mx= 50
    my= random.randint(1,gamearea[1])
    mz= random.randint(1,gamearea[2])    
    return((mx,my,mz))
