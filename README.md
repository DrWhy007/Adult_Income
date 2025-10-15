# Analyse Exploratoire du Dataset "Adult Income"

Ce projet réalise une analyse exploratoire de données sur le jeu de données "Adult Income" provenant de la base de données de recensement de 1994. L'objectif est de nettoyer, analyser et visualiser les données pour identifier les facteurs démographiques et professionnels qui influencent le niveau de revenu.

## Structure du Projet

Le code est organisé de manière modulaire pour séparer les différentes étapes du processus d'analyse.

-   `main.py`: Le script principal qui orchestre l'ensemble du pipeline, de l'installation des dépendances à la génération des graphiques.
-   `data_loader.py`: Module responsable du chargement du fichier CSV.
-   `data_cleaner.py`: Gère le nettoyage des données, y compris le traitement des valeurs manquantes et l'encodage des variables catégorielles.
-   `data_analyzer.py`: Contient les fonctions pour effectuer les analyses statistiques et les regroupements de données.
-   `visualizer.py`: Module dédié à la création et à la sauvegarde de toutes les visualisations.
-   `data/`: Dossier contenant le jeu de données `adult.csv`.
-   `visuals/`: Dossier de sortie où les graphiques générés sont sauvegardés.
-   `requirements.txt`: Liste les bibliothèques Python externes nécessaires.

## Installation et Utilisation

Pour exécuter ce projet, suivez ces étapes :

1.  **Clonez le dépôt :**
    ```bash
    git clone [https://github.com/DrWhy007/Adult_Income.git](https://github.com/DrWhy007/Adult_Income.git)
    cd Adult_Income
    ```

2.  **Exécutez le script principal :**
    Le script `main.py` est conçu pour gérer automatiquement l'environnement.
    ```bash
    python main.py
    ```
    -   Lors de la première exécution, si aucun environnement virtuel n'est actif, le script vous proposera d'en créer un. Si vous acceptez, il vous indiquera la commande à exécuter pour l'activer.
    -   Une fois l'environnement activé, relancez le script. Il vérifiera et installera automatiquement les dépendances listées dans `requirements.txt`.

3.  **Résultats :**
    Les résultats des analyses s'afficheront dans le terminal, et tous les graphiques seront sauvegardés dans le dossier `/visuals`.

## Analyse et Résultats Obtenus

L'analyse exploratoire a permis de dégager plusieurs tendances clés sur le profil de la population étudiée.

Le profil démographique dominant est celui d'un individu dans la force de l'âge, avec une forte concentration entre 20 et 45 ans. L'échantillon présente une surreprésentation masculine et une très large majorité des individus (près de 70%) travaille dans le secteur privé.

Une norme sociale forte semble se dessiner autour de la semaine de 40 heures. Cette durée de travail est atteinte tôt dans la carrière et reste remarquablement stable tout au long de la vie active, avant de diminuer logiquement après 60 ans.

Ces observations initiales constituent une base solide pour des analyses plus poussées, notamment la construction d'un modèle prédictif pour estimer le revenu d'un individu en fonction de ces caractéristiques.

## Technologies Utilisées

-   Python 3
-   Pandas
-   Matplotlib