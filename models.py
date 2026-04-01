
class Characters:
    def __init__(self, name, atk, deff, pv):
        self.name = name
        self.atk = atk
        self.deff = deff
        self.pv = pv
        self.pvMax = pv
        
    def attack(self, character):
        # Calcul des dégat
        degat = self.attackDefense(character)
        # Enlever les pv
        character.pvDegat(degat)
        
    def attackDefense(self, character):
        # Vérification des dégats
        if self.atk - character.deff > 0:
            return self.atk - character.deff
        return 0
    
    def pvDegat(self, degat):
        if self.pv - degat < 0:
            self.pv = 0
        else:
            self.pv -= degat
            
    def is_dead(self):
        if self.pv == 0:
            return True
        return False
    
    def effect(self, listOfEffect):
        # Ajout atk
        self.atk += listOfEffect[1]
        # Ajout def
        self.deff += listOfEffect[2]
        # Ajout pv
        if self.pv + listOfEffect[0] > self.pvMax:
            self.pv = self.pvMax
        else:
            self.pv += listOfEffect[0]
        

        
    
class Team():
    def __init__(self):
        self.team = []
        self.inventaire = []