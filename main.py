import utils, game, models


def mainMenu():
    while True:
        # Choix utilisateur
        userChoice = choiceUser()
        print()
        if userChoice == "1":
            #Démarrer le jeu
            startPlay()
        elif userChoice == "2":
            # Afficher le classement
            showTop10Ranking()
        else:
        # Quitter
            break

def choiceUser():
    while True:
        # Entrer la réponse
        userAnswer = answerUser()
        #Valider la réponse
        if validationUser(userAnswer):
            return userAnswer
    
def answerUser():
    userAnswer = input("Tu dois choisir une de ces proposition \n  1-Démarrer le jeu \n  2-Afficher le classement \n  3-Quitter \nQue choisis-tu (1,2,3) : ")
    return userAnswer

def validationUser(answer):
    if answer in ["1","2","3"]:
        return True
    return False

def startPlay():
    # Choix nom utilisateur
    userNameChoice = utils.choiceNameUser()
    print()
    while True:
        # Creation équipe
        teamChoice = choiceTeamUser()
        # Combat
        nbManche = game.combatStart(teamChoice)
        # Enregistrer score
        utils.BaseInScore(userNameChoice, nbManche)
        # Afficher classement
        showMyRanking(userNameChoice,nbManche)
        # Proposition de rejouer
        if replay():
            break

def choiceTeamUser():
    # Création de l'équipe
    myTeam = models.Team()
    while len(myTeam.team) != 3:
        # Affichage des choix
        utils.showCharacters()
        # Choix un personnage
        characterChoice = input("Choisit un personnage : ")
        print()
        # Vérification
        if characterVerificationchoice(characterChoice, myTeam.team):
            # Mise ne place en Class
            characterAdd = utils.characterInClass(characterChoice)
            # Ajout personnage
            myTeam.team.append(characterAdd)
            #Afficher personnage
            showMyCharacters(myTeam.team)
            print()
    return myTeam
        

def characterVerificationchoice(characterChoice, listChoiceCharacters):
    # Vérification dans la liste des personnages et pas déjà pris
    if utils.charactersInListOfCharacters(characterChoice) and charactersInList(characterChoice, listChoiceCharacters):
        return True
    return False


    
def charactersInList(characterChoice, listChoiceCharacters):
    for character in  listChoiceCharacters:
        if characterChoice == character.name:
            print("Personnage déjà pris")
            print()
            return False
    return True
    
def showMyCharacters(listChoiceCharacters):
    print("Mon équipe : ")
    for character in listChoiceCharacters:
        print(f"{character.name} : {character.atk} ATK -- {character.deff} DEF -- {character.pv} PV")


def showMyRanking(userNameChoice,nbManche):
    # Récupérer les 3 meilleurs scores
    bestScore = utils.scoreBest(userNameChoice)
    # Afficher le score actuelle et les 3 meilleurs scores
    showRanking(bestScore, nbManche)
    
def showRanking(bestScore, nbManche):
    print("-"*20)
    print(f"Mon score : {nbManche}")
    print()
    print("Mon classement")
    for i in range(len(bestScore)):
        print(f"{i+1}- {bestScore[i]}")
    print("-"*20)
        
def replay():
    while True:
        choix = input("Tu veux rejouer : (o/n) ")
        if choix == "o":
            return False
        elif choix == "n":
            return True
        else:
            print("La réponse est soit o ou n")

def showTop10Ranking():
    # Récupération des scores des joueur
    listNameScore = utils.recupTop10()
    # Afficher le classement des 10
    print("Top 10")
    showTop10(listNameScore)
    print()
    
def showTop10(listNameScore):
    for i in range(10):
        # Chercher un top
        findTop = topFind(listNameScore)
        # Affichage top
        print(f"{i+1}- {findTop[0][0]} : {findTop[1]}")


def topFind(listNameScore):
    # Recherche du meilleur score
    bestScore = findBestScore(listNameScore)
    # Suppression du score utilisé
    deleteElement = list(bestScore.values())[0].pop(0)
    return [list(bestScore.keys()), deleteElement]

def findBestScore(listNameScore):
    bestNameValue = {"Pas de score" : [-1]}
    for dico in listNameScore:
        #Liste Vide
        if list(dico.values())[0] != []:
            # Supérieur à l'origine
            if list(dico.values())[0][0] > list(bestNameValue.values())[0][0]:
                bestNameValue = dico
    return bestNameValue
    
mainMenu()