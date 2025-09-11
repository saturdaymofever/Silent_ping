import os, random

def submarine():
    print("                         |\\")
    print("                         | \\")
    print("                         |  \\")
    print("      ___________________/----\\______________________________")
    print("     /                                                       \\")
    print("    |   ==        ==        ==        ==        ==        ==   |")
    print("    |   ()        ()        ()        ()        ()        ()   |")
    print("    |                                                         |")
    print("     \\______________________________________________________/")
    print("              \\                                        /")
    print("               \\______________________________________/")
    print("                        ||                 ||")
    print("                        ||                 ||")
    print("                        ~~                 ~~")
    print("")
    print("==============================================================")
    print("                     Silent Ping  Alpha 0.10")
    print("==============================================================")

def clear():
    os.system('clear')

def coordInit(gamearea):
    #initialisation des coordonnées, on les sépare de 50 unité sur l'axe x
    for coord in gamearea:
        mx= 50
        my= random.randint(1,coord[1])
        mz= random.randint(1,coord[2])  
    coord = [(mx,my,mz)]  
    return(coord)

def coordInitEnemy(gamearea):
    #initialisation des coordonnées
    for coord in gamearea:
        ex= 100
        ey= random.randint(1,coord[1])
        ez= random.randint(1,coord[2])
    eCoord = [(ex,ey,ez)]
    return(eCoord)
