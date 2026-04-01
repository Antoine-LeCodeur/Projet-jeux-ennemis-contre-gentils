from pymongo import MongoClient
import models, random

client = MongoClient("mongodb://localhost:27017/")
db = client["ma_base"]
items = db["items"]

def choiceNameUser():
    while True:
        # Demande du nom
        nameAnswer = answerName()
        # Vérification
        if verificationAnswerName(nameAnswer):
            # Ajout à la base de donnée
            return addUser(nameAnswer)

    
def answerName():
    name = input("Choisit ton nom : ")
    return name

def verificationAnswerName(name):
    # liste des utilisateur
    userList = listUser()
    # Vérification pas déjà utiliser
    return UseAlreadyUser(name, userList)
    
def listUser():
    userList = list(db["user"].find({},{"_id" : 0, "name" : 1}))
    return userList
    
def UseAlreadyUser(name, userList):
    for userName in userList:
        if userName["name"] == name:
            return False
    return True    

def addUser(name):
    db["user"].insert_one({"name" : name, "score" : [] })
    return name

def showCharacters():
    for characters in list(db["characters"].find()):
        print(f"{characters["name"]} : {characters["ATK"]} ATK -- {characters["DEF"]} DEF -- {characters["PV"]} PV")
        

def charactersInListOfCharacters(characterChoice):
    for characters in list(db["characters"].find()):
        if characters["name"] == characterChoice:
            return True
    print("Personnage innexistant")
    print()
    return False
    
    
def characterInClass(characterChoice):
    for characters in list(db["characters"].find()):
        if characters["name"] == characterChoice:
            return models.Characters(characters["name"],characters["ATK"],characters["DEF"], characters["PV"])
        
def choiceBot():
    # Création de l'aquipe Bot
    botTeam = models.Team()
    # Liste des bots
    listBot = list(db["enemies"].find())
    # Chosit un bot
    bot = random.choice(listBot)
    # Mettre en forme Class
    bot = models.Characters(bot["name"],bot["ATK"],bot["DEF"], bot["PV"])
    botTeam.team.append(bot)
    return botTeam

def classCreate(botTeam):
    bot = models.Characters(bot["name"],bot["ATK"],bot["DEF"], bot["PV"])
    botTeam.team.append(bot)
    
def BaseInScore(userNameChoice, nbManche):
    # Liste des joueurs
    updateScore = scoreUpdate(userNameChoice, nbManche)
    # Ajouter le score
    db["user"].update_one({"name" : userNameChoice}, {"$set" : {"score" : updateScore}})
    
def scoreUpdate(userNameChoice, nbManche):
    # Chercher joueur dans le score dans la  base de données
    playerScore = list(db["user"].find({"name" : userNameChoice}))[0]["score"]
    # Ajout du score
    playerScore.append(nbManche)
    return sorted(playerScore, reverse=True)

def scoreBest(userNameChoice):
    # Récupération des scores
    score = list(db["user"].find({"name" : userNameChoice}))[0]["score"]
    # Vérification
    return verificationOfScore(score)
    
    
def verificationOfScore(score):
    # Liste plus de trois
    if len(score) > 3:
        return score[0:3]
    return score
        
def recupTop10():
    # Liste des noms et des scores
    nameScore = list(db["user"].find({},{"_id" : 0, }))
    # Association des noms aux scores
    dicoOfNameScore = ScoreNameDico(nameScore)
    return dicoOfNameScore

def ScoreNameDico(nameScore):
    Listdico = []
    for element in nameScore:
        dico = {}
        dico[element["name"]] = element["score"]
        Listdico.append(dico)
    return Listdico

def nameObject():
    return ([name["name"] for name in list(db["items"].find({},{"_id" : 0,"stats" : 0}))])
    
def recupEffect(objectchoice):
    return list(items.find_one({"name": objectchoice},{"_id" : 0,"name" : 0})["stats"].values())
    
def showExplication():
    print("Explication des items : ")
    for object in (list(db["items"].find({},{"_id" : 0}))):
        print(f"- {object["name"]} : {object["stats"]["pv"]} PV -- {object["stats"]["def"]} DEF -- {object["stats"]["atk"]} ATK ")
    print()
    
