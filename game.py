import utils, time, random

def combatStart(teamChoice):
    manche = 1
    while True:
        # Choix du combatant adverse
        botChoice = utils.choiceBot()
        # Annonce de la manche
        print()
        print("-"*20)
        print(f"Manche {manche}")
        print("-"*20)
        print()
        # Combat une manche
        oneCombat(teamChoice.team, botChoice.team)
        # Vérification fin de partie
        if verificationListNotEmpty(teamChoice.team):
            return manche
        # Attribution d'un objet au hasard
        giveobjet(teamChoice)
        # Choix utilisation objet
        useobject(teamChoice)
        # Afficher Stat nouvelle team
        showCharactersStat(teamChoice)
        manche += 1

        
def oneCombat(teamChoice, botChoice):
    phase = 1
    while True:
        # Attaque de notre équipe
        teamAttack(teamChoice, botChoice)
        # Affichage des participants
        showCharactersFight(teamChoice, botChoice, phase)
        # Vérification mort bot
        if botChoice[0].is_dead():
            break
        phase += 1
        # Attaque adversaire
        botAttack(teamChoice, botChoice)
        # Affichage des participants
        showCharactersFight(teamChoice, botChoice, phase)
        # Vérification team mort
        verificationDead(teamChoice)
        # Vérification fin de partie
        if verificationListNotEmpty(teamChoice):
            break
        phase += 1
        
def teamAttack(teamChoice, botChoice):
    # Chaque personnage attaque
    for character in teamChoice:
        character.attack(botChoice[0])
    
def botAttack(teamChoice, botChoice):
    # Choix du personnage
    character = random.choice(teamChoice)
    # Attaque personnage
    botChoice[0].attack(character)
    
def verificationDead(teamChoice):
    for character in teamChoice:
        if character.is_dead():
            teamChoice.remove(character)
            
def verificationListNotEmpty(teamChoice):
    if teamChoice == []:
        return True
    return False

def showCharactersFight(teamChoice, botChoice, phase):
    time.sleep(1)
    print("-"*20)
    print(f"Phase {phase}")
    print()
    # Afficher notre équipe
    showCharacters(teamChoice)
    print()
    # Afficher le bot
    showBot(botChoice)
    print("-"*20)
    
def showCharacters(teamChoice):
    for characters in teamChoice:
        print(f"{characters.name} : {characters.pv}/{characters.pvMax} PV")
        
def showBot(botiChoice):
    print(f"{botiChoice[0].name} : {botiChoice[0].pv}/{botiChoice[0].pvMax} PV")
    
def giveobjet(teamChoice):
    object = utils.nameObject()
    probability = [0.18,0.1,0.06,0.18,0.1,0.06,0.18,0.1,0.06,0.01]
    # Choix object
    objet_choisi = random.choices(object, probability)[0]
    # Ajout à l'inventaire
    teamChoice.inventaire.append(objet_choisi)
    
def useobject(teamChoice):
    while True:
        # Voir les choix possible
        showObject(teamChoice)
        print()
        # Choisir un choix
        objectchoice = input("Que choisis-tu : ")
        # Vérification object dans l'inventaire
        if objectchoice in teamChoice.inventaire:
            # Choix personnages
            charatcer = objectApplication(teamChoice)
            # Application de l'effet
            addeffect(objectchoice, charatcer, teamChoice)
            teamChoice.inventaire.remove(objectchoice)
        elif objectchoice == "Rien faire":
            break
        elif objectchoice == "Explication":
            utils.showExplication()
    
def showObject(teamChoice):
    print("Inventaire")
    for object in teamChoice.inventaire:
        print(f"- {object} ")
    print("Explication")
    print("Rien faire")

def objectApplication(teamChoice):
    while True:
        # Voir les personnages
        showCharactersStat(teamChoice)
        # Demande sur quel personnage
        characterChoice = input("Quel personnage choisis-tu : ")
        # Vérification bien écrit
        if characterChoice in [character.name for character in teamChoice.team]:
            return characterChoice

def showCharactersStat(teamChoice):
    for character in teamChoice.team:
        print(f"{character.name} : {character.atk} ATK -- {character.deff} DEF -- {character.pv}/{character.pvMax} PV")

def addeffect(objectchoice, charatcer, teamChoice):
    # Récupération des effets
    effect = utils.recupEffect(objectchoice)
    # Récupération du personnages
    charatcerEffect = recupCharacter(charatcer, teamChoice)
    # Ajout des effets
    charatcerEffect.effect(effect)
    
def recupCharacter(charatcer, teamChoice):
    for c in teamChoice.team:
        if c.name == charatcer:
            return c
            