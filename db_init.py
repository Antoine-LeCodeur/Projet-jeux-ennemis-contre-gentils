from pymongo import MongoClient



client = MongoClient("mongodb://localhost:27017/")



db = client["ma_base"]
characters = db["characters"]
enemies = db["enemies"]
user = db["user"]
collection = db["items"]  





items_stats = {
    "potion légère": {"pv": 10, "atk": 0, "def": 0},
    "potion moyenne": {"pv": 25, "atk": 0, "def": 0},
    "potion forte": {"pv": 50, "atk": 0, "def": 0},

    "bouclier léger": {"pv": 0, "atk": 0, "def": 3},
    "bouclier moyen": {"pv": 0, "atk": 0, "def": 6},
    "bouclier fort": {"pv": 0, "atk": 0, "def": 10},

    "épée légère": {"pv": 0, "atk": 3, "def": 0},
    "épée moyenne": {"pv": 0, "atk": 6, "def": 0},
    "épée forte": {"pv": 0, "atk": 10, "def": 0},

    "full": {"pv": 50, "atk": 10, "def": 10}
}


documents = [
    {"name": name, "stats": stats} for name, stats in items_stats.items()]



list_characters = {
    "name" : ["Guerrier", "Mage","Archer","Voleur","Paladin","Sorcier","Chevalier","Moine","Berserker","Chasseur"],
    "ATK": [15, 20, 18, 22, 14, 25, 17, 19, 23, 16],
    "DEF" : [10, 5,7,8,12, 3,15, 9, 6, 11],
    "PV" : [100,80,90,85,110,70,120,95,105,100]
    
}
list_enemies = {
    "name" : ["Gobelin","Orc","Dragon","Zombie","Troll","Spectre","Golem","Vampire","Loup-Garou","Squelette"],
    "ATK" : [10,20,35,12,25,18,30,22,28, 15],
    'DEF' : [5,8,20,6,15,10,25,12,18,7],
    'PV' : [50,120,300,70,200,100,250,150,180,90]
    
}

for i in range(len(list_characters["name"])):
    characters.insert_one({"name" : list_characters["name"][i], "ATK": list_characters["ATK"][i], "DEF" : list_characters["DEF"][i], "PV": list_characters["PV"][i]})
    enemies.insert_one({"name" : list_enemies["name"][i], "ATK": list_enemies["ATK"][i], "DEF" : list_enemies["DEF"][i], "PV": list_enemies["PV"][i]})
collection.insert_many(documents)
    
    
    
    
