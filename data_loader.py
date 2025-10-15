import pandas as pd

def load_data(file_path):
    """Charge le dataset Adult Income depuis un fichier CSV."""
    print("1. Chargement des données...")
    try:
        df = pd.read_csv(file_path, na_values='?', skipinitialspace=True)
        print("-> Données chargées avec succès.")
        return df
    except FileNotFoundError:
        print(f"Erreur : Le fichier '{file_path}' n'a pas été trouvé.")
        return None