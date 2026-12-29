# project_library
application de gestion de bibliothèque 

## Objectif

Application en ligne de commande (menu texte) qui utilise une base de données PostgreSQL de bibliothèque. Elle permet de lire, ajouter et modifier des données, d'appliquer les règles de gestion et de produire des statistiques.

## Fonctionnalités

- Afficher la liste des livres et des adhérents
- Rechercher un livre par titre, auteur ou catégorie
- Ajouter un adhérent, un livre (avec création d'auteur), un auteur, un exemplaire
- Enregistrer un emprunt et un retour
- Réserver un livre indisponible
- Tableau de bord : livres les plus empruntés, adhérents en retard, total des pénalités
- Export CSV des statistiques

## Règles de gestion

- Un emprunt est refusé si l'adhérent a atteint le maximum d'emprunts de son abonnement
- Un emprunt est refusé si l'exemplaire est déjà emprunté
- Une pénalité est calculée automatiquement en cas de retard (100 par jour, modifiable avec `TARIF_PAR_JOUR` dans `emprunts.py`)
- Une réservation est refusée si le livre est disponible

## Prérequis

- Python 3
- PostgreSQL avec la base de la bibliothèque déjà créée
- Git

## Installation

1. Cloner le projet :


https://github.com/samiraleilaadamekamagate-wq/project_library


2. Installer les dépendances :

pip install psycopg2-binary python-dotenv


3. Créer un fichier `.env` à la racine du projet (ce fichier n'est jamais envoyé sur GitHub) :


DB_HOST=localhost
DB_PORT=5432
DB_USER=postgres
DB_PASSWORD=Kamlei03
DB_NAME=bibliothequebd


## Utilisation

Lancer l'application :

python main.py


Le menu propose :

| Choix | Action |
|---|---|
| 1 | Voir la liste des livres |
| 2 | Voir la liste des adhérents |
| 3 | Rechercher un livre |
| 4 | Ajouter un adhérent |
| 5 | Ajouter un livre |
| 6 | Ajouter un exemplaire |
| 7 | Enregistrer un emprunt |
| 8 | Enregistrer un retour |
| 9 | Ajouter un auteur |
| 10 | Réserver un livre |
| 11 | Tableau de bord |
| 12 | Exporter les statistiques en CSV |
| 0 | Quitter |

## Structure du projet

├── main.py        # menu principal
├── database.py    # connexion à la base
├── livres.py      # livres, auteurs, exemplaires
├── adherents.py   # adhérents
├── emprunts.py    # emprunts, retours, pénalités, réservations
├── stats.py       # statistiques et export CSV
├── .env           # identifiants (non versionné)
└── README.md



### Menu principal
[Menu](captures/menu.png)

### Recherche d'un livre
[Recherche](captures/recherche.png)

### Emprunt refusé (limite atteinte)
[Limite](captures/emprunt_refuse.png)

### Retour avec pénalité
[Penalite](captures/penalite.png)

### Tableau de bord
[Tableau de bord](captures/tableau_de_bord.png)

### Export CSV ouvert dans Excel
[Export CSV](captures/export_csv.png)

## Tests

Les scénarios testés sont listés dans `TESTS.md`.

## Auteur

samira Kamagate