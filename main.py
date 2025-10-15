import sys
import os
import subprocess
from importlib.metadata import distributions

def manage_virtual_environment():

    #### Gère la logique de l'environnement virtuel en demandant à l'utilisateur ce qu'il souhaite faire.

    if sys.prefix != sys.base_prefix:
        print("Environnement virtuel détecté et actif.")
        return

    print("Aucun environnement virtuel n'est actif.")
    choice = input("Voulez-vous utiliser un environnement virtuel (recommandé) ? [y/n]: ").lower().strip()

    if choice.startswith('y'):
        venv_dir = '.venv'
        if not os.path.exists(venv_dir):
            print(f"Création de l'environnement virtuel '{venv_dir}'...")
            try:
                subprocess.check_call([sys.executable, '-m', 'venv', venv_dir])
                print("-> Environnement virtuel créé avec succès.")
            except subprocess.CalledProcessError as e:
                print(f"ERREUR : La création de l'environnement a échoué. {e}")
                sys.exit(1)

        print("\n" + "="*60)
        print("ACTION REQUISE : Veuillez activer votre environnement virtuel.")
        print("="*60)
        if sys.platform == "win32":
            print(f"  Dans votre terminal, exécutez : .\\{venv_dir}\\Scripts\\activate")
        else:
            print(f"  Dans votre terminal, exécutez : source {venv_dir}/bin/activate")
        print("\nUne fois l'environnement activé, relancez ce script : python main.py")
        print("="*60)
        sys.exit(0)

    elif choice.startswith('n'):
        print("Vous avez choisi de ne pas utiliser d'environnement virtuel.")
        print("Les paquets seront installés dans l'environnement global de Python.")
        return 

    else:
        print("Réponse non valide. Arrêt du script.")
        sys.exit(1)

def install_packages():
    """Vérifie et installe les packages manquants."""
    required_packages = {'pandas', 'matplotlib', 'numpy'}
    
    installed_packages = {dist.metadata['name'].lower() for dist in distributions()}
    
    missing_packages = required_packages - installed_packages

    if missing_packages:
        print(f"\nPackages manquants détectés : {', '.join(missing_packages)}. Installation...")
        python_executable = sys.executable
        try:
            subprocess.check_call([python_executable, '-m', 'pip', 'install', *missing_packages], stdout=subprocess.DEVNULL)
            print("-> Installation réussie.")
        except subprocess.CalledProcessError as e:
            print(f"ERREUR : L'installation des packages a échoué. {e}")
            sys.exit(1)
    else:
        print("\nToutes les dépendances sont déjà installées. Aucune action nécessaire.")

if __name__ == "__main__":
    print("--- Démarrage du projet d'analyse 'Adult Income' ---")

    # Étape 1 : Gérer l'environnement virtuel selon le choix de l'utilisateur
    manage_virtual_environment()

    # Étape 2 : Installer les dépendances (dans le venv ou globalement)
    install_packages()

    # Étape 3 : Importer les modules et exécuter le pipeline d'analyse
    from data_loader import load_data
    from data_cleaner import clean_data, encode_categorical_features
    from data_analyzer import analyze_data
    from visualizer import generate_visualizations

    def run_pipeline():
        """Exécute le pipeline complet d'analyse de données."""
        file_path = 'data/adult.csv'
        df = load_data(file_path)

        if df is not None:
            df_cleaned = clean_data(df)
            analyze_data(df_cleaned)
            df_encoded = encode_categorical_features(df_cleaned)
            print("\n   Aperçu des données après encodage :")
            print(df_encoded.head())
            generate_visualizations(df_cleaned)

        print("\n--- Pipeline d'analyse terminé. ---")

    run_pipeline()