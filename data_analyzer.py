def analyze_data(df):
    ### Effectue les analyses et regroupements sur le DataFrame.
    print("\n3. Analyse et regroupement...")
    if df is None:
        return

    print("\na) Moyenne d'âge et d'heures travaillées par sexe :")
    print(df.groupby('sex')[['age', 'hours.per.week']].mean())

    print("\nb) Proportion de revenu par niveau d'éducation (%) :")
    print(df.groupby('education')['income'].value_counts(normalize=True).unstack() * 100)
    print("-> Analyse terminée.")