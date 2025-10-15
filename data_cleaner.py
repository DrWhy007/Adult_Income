import pandas as pd

def clean_data(df):
    """Nettoie le DataFrame en gérant les valeurs manquantes."""
    print("\n2. Nettoyage des données...")
    if df is None:
        return None

    # a. Gestion des valeurs manquantes
    cols_to_clean = ['workclass', 'occupation', 'native.country']
    for col in cols_to_clean:
        if col in df.columns and df[col].isnull().any():
            mode = df[col].mode()[0]
            df[col].fillna(mode, inplace=True)
    print("-> Gestion des valeurs manquantes terminée.")

    # b. Décision sur les valeurs aberrantes (réponse à l'exigence du projet)
    print("\n   b. Gestion des valeurs aberrantes...")
    print("-> Décision prise : Les valeurs aberrantes sont conservées pour l'analyse.")
            
    return df

def encode_categorical_features(df):

    ### Applique un encodage sur les variables catégorielles pour répondre aux besoins du projet.
    
    print("\n   c. Encodage des variables catégorielles...")
    if df is None:
        return None
        
    df_encoded = df.copy()

    # Encodage binaire pour 'income'
    df_encoded['income'] = df_encoded['income'].apply(lambda x: 1 if x == '>50K' else 0)

    # Encodage One-Hot pour quelques variables, en supprimant la première catégorie pour éviter la redondance
    df_encoded = pd.get_dummies(df_encoded, columns=['sex', 'race', 'relationship'], drop_first=True)

    print("-> Encodage terminé.")
    return df_encoded