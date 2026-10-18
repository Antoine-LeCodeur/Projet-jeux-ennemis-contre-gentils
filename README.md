# Ennemis contre Gentils

## Présentation du projet

Ennemis contre Gentils est un jeu développé en Python dans lequel le joueur constitue une équipe de trois personnages pour affronter des ennemis au fil de plusieurs manches.

L'objectif est de survivre le plus longtemps possible et d'obtenir le meilleur score.

Les données du jeu sont stockées dans une base de données MongoDB.

## Fonctionnalités

- Création d'un joueur avec un nom unique.
- Sélection de trois personnages pour former une équipe.
- Combats contre différents ennemis.
- Système de manches successives.
- Gestion des points de vie (PV), de l'attaque (ATK) et de la défense (DEF).
- Obtention aléatoire d'objets après les combats.
- Amélioration des personnages grâce aux objets.
- Enregistrement des scores dans MongoDB.
- Consultation des trois meilleurs scores personnels.
- Affichage du classement général des dix meilleurs scores.

## Technologies utilisées

- Python
- MongoDB
- PyMongo

## Prérequis

Avant de lancer le jeu, vous devez installer :
- Python
- MongoDB
- pip

## Installation

### 1. Récupérer le projet

Téléchargez le projet et ouvrez un terminal dans son dossier principal.

### 2. Créer un environnement virtuel

```bash
python -m venv .venv
```

### 3. Activer l'environnement virtuel

**Windows :**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS :**

```bash
source .venv/bin/activate
```

### 4. Installer les dépendances

```bash
pip install pymongo
```

## Configuration de MongoDB

Le jeu utilise une instance MongoDB locale.

**Adresse de connexion :**

```text
mongodb://localhost:27017/
```

**Nom de la base de données :**

```text
ma_base
```

### Collections utilisées

| Collection | Description |
|---|---|
| `user` | Informations des joueurs et scores |
| `characters` | Personnages disponibles |
| `enemies` | Ennemis du jeu |
| `items` | Objets et effets associés |

MongoDB doit être démarré avant de lancer le jeu.

## Initialisation de la base de données

Le fichier `db_init.py` permet d'insérer les données initiales dans MongoDB, notamment les personnages, les ennemis et les objets.

Exécutez la commande suivante :

```bash
python db_init.py
```

**Attention :** exécuter plusieurs fois ce script peut créer des doublons dans la base de données.

## Lancer le jeu

Une fois MongoDB démarré et la base de données initialisée, lancez le jeu avec :

```bash
python main.py
```

Le menu principal permet de :

1. Démarrer une partie.
2. Consulter le classement général.
3. Quitter le jeu.

## Déroulement d'une partie

### 1. Création du joueur

Le joueur choisit un nom unique pour commencer une partie.

### 2. Sélection de l'équipe

Le joueur sélectionne trois personnages parmi ceux disponibles.

Chaque personnage possède :
- Des points de vie (PV).
- Une valeur d'attaque (ATK).
- Une valeur de défense (DEF).

### 3. Combats

L'équipe affronte des ennemis au cours de différentes manches.

Les attaques infligent des dégâts en fonction des caractéristiques des combattants.

Un personnage dont les points de vie atteignent zéro est éliminé.

### 4. Utilisation des objets

Après une manche remportée, le joueur peut obtenir un objet aléatoire.

Les objets permettent notamment de restaurer les points de vie ou d'améliorer les caractéristiques d'un personnage.

### 5. Enregistrement des scores

À la fin de la partie, le score est enregistré dans MongoDB.

Le joueur peut ensuite consulter ses meilleurs résultats et le classement général.

## Structure du projet

```text
Projet-jeux-ennemis-contre-gentils/
├── README.md
├── main.py
├── game.py
├── models.py
├── utils.py
├── db_init.py
└── .vscode/
```

## Rôle des fichiers

| Fichier | Rôle |
|---|---|
| `main.py` | Menu principal et interactions avec le joueur |
| `game.py` | Gestion des combats et des manches |
| `models.py` | Classes des personnages et des équipes |
| `utils.py` | Fonctions utilitaires et accès à MongoDB |
| `db_init.py` | Initialisation de la base de données |
| `README.md` | Documentation du projet |

## Améliorations possibles

- Ajouter une interface graphique.
- Ajouter de nouveaux personnages et ennemis.
- Créer de nouveaux objets.
- Ajouter plusieurs niveaux de difficulté.
- Permettre de sauvegarder et de reprendre une partie.
- Améliorer le système de classement.
- Ajouter des tests automatisés.

## Auteur

Projet Python : Ennemis contre Gentils.
