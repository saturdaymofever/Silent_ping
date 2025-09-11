class Player():
    name = ""
    coord = ()
    torpedoes_amount = None
    last_know_enemy_position = None
    def __init__(self, name, coord, torpedoes_amount):
        self.name = name
        self.coord = coord
        self.torpedoes_amount = torpedoes_amount