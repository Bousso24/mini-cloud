# Projet MINI CLOUD LOCAL + ANALYSE DES DONNEES
Titre : Mise en place d’une plateforme Cloud locale de collecte et d’analyse des ventes

On va créer une petite application web pour enregistrer des ventes dans une base de données.
Ce programme permet de :

1. Afficher un formulaire web
2. Récupérer les données saisies par l’utilisateur
3. Enregistrer ces données dans une base SQLite
4. Confirmer que la vente a été enregistrée

## Outils à utiliser
-> Python Flask
-> SQLite ou MySQL
-> Power BI Desktop
-> CSV
-> Docker 
Python Flask : c est une application web qui ecoute sur un port http permet d envoyer des requetes(CREATE,GET, PUT, DELETE)
SQLite/MySQL: c est une base de donnees relationnelle pour le stockage des donnees
Power BI Desktop: Analytics
CSV: 
Docker: docker est une plateforme open source de conteneurisation qui permet d empaqueter une application et toutes ses dependances dans un conteneur leger et portable.

## ÉTAPE 1 : créer l’application web locale 
Creons un fichier app.py
dans le fichier on va:
-> Creer l appication web Flask
-> Definir une fonction pour creer la base de donnees
-> Definir une fonction pour acceder a route (/)
-> Definir une fonction pour recuperer les informations du produit apres soummission et l enregistrer dans la base donnee
-> Demarrer le serveur web

## Architecture du projet

                                                    Utilisateur
                                                        |
                                                        ▼
                                                Application web Flask
                                                        |
                                                        ▼
                                                Base de donne SQLilte
                                                        |
                                                        ▼
                                                Fichier CSV export
                                                        |
                                                        ▼
                                                Power BI Dashboard


## ÉTAPE 2 : insérer des données
Ajouter au moins 20 ventes 
Exemple :
Produit            Quantité                 Prix
PC                 2                        350000
Clavier            5                        15000
Souris             3                        10000
Écran              1                        120000
-> Verifier dans la base de donnees les donnees enregistrees.
## ÉTAPE 3 : exporter les données vers CSV
Creons maintenant notre fichier export_csv.py 
Ce script connecte une base SQLite, lit toutes les ventes, et les exporte dans un fichier CSV.

CSV = Comma-Separated Values (Valeurs séparées par des virgules)
* L'export CSV est une fonctionnalité qui permet de convertir des données généralement depuis une base de données, un tableau, ou une application vers un fichier texte où chaque ligne représente un enregistrement et les colonnes sont séparées par des virgules.

L'export CSV est une fonctionnalité essentielle dans les applications de gestion car elle permet aux utilisateurs de récupérer leurs données pour les analyser dans leurs outils.
on va installer la bibliotheque pandas,'pip install pandas'
pandas : Bibliothèque puissante pour l'analyse de données
À quoi sert pandas ?
. Lire/écrire des fichiers (CSV, Excel, JSON, SQL...)
. Manipuler des tableaux de données (DataFrames)
. Analyser et transformer des données

0n va utiliser les donnees extraits dans le fichier 'vente.csv' pour les analyser via Power BI. 

## ÉTAPE 5 : analyse des données dans Power BI
Qu'est-ce que Power BI ?
Power BI est un outil de business intelligence (BI) créé par Microsoft qui permet de :

-> Visualiser des données sous forme de graphiques interactifs
-> Analyser des tendances et des performances
-> Créer des tableaux de bord (dashboards)
-> Partager des rapports dynamiques

Power Query est un outil de transformation de donnees qui vous permet de connecter d organiser et nettoyer avant de les charger dans power bi.