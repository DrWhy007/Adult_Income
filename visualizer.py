import matplotlib.pyplot as plt
import os

# Fonctions de création pour chaque graphique individuel

def create_histogram(df, folder='visuals'):
    """Génère un histogramme de la distribution de l'âge."""
    plt.figure(figsize=(10, 6))
    plt.hist(df['age'], bins=30, edgecolor='black', color='dodgerblue', alpha=0.7)
    plt.title("Distribution de l'âge des individus", fontsize=16)
    plt.xlabel("Âge", fontsize=12)
    plt.ylabel("Nombre d'individus", fontsize=12)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.savefig(os.path.join(folder, 'histogram_age.png'))
    plt.close()
    print("-> Graphique 'histogram_age.png' sauvegardé.")

def create_bar_chart(df, folder='visuals'):
    """Génère un diagramme à barres comparant le nombre d'individus par sexe."""
    sex_counts = df['sex'].value_counts()
    plt.figure(figsize=(8, 6))
    sex_counts.plot(kind='bar', color=['lightcoral', 'steelblue'], rot=0)
    plt.title("Nombre d'individus par Sexe", fontsize=16)
    plt.xlabel("Sexe", fontsize=12)
    plt.ylabel("Nombre d'individus", fontsize=12)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.savefig(os.path.join(folder, 'barchart_sex.png'))
    plt.close()
    print("-> Graphique 'barchart_sex.png' sauvegardé.")

def create_pie_chart(df, folder='visuals'):
    """Génère un diagramme circulaire pour la répartition par catégorie d'emploi."""
    workclass_counts = df['workclass'].value_counts()
    plt.figure(figsize=(12, 8))
    plt.pie(workclass_counts, labels=workclass_counts.index, autopct='%1.1f%%', startangle=140, wedgeprops={'edgecolor': 'black'})
    plt.title("Répartition des individus par Catégorie d'Emploi", fontsize=16)
    plt.axis('equal')
    plt.savefig(os.path.join(folder, 'piechart_workclass.png'))
    plt.close()
    print("-> Graphique 'piechart_workclass.png' sauvegardé.")

def create_boxplot(df, folder='visuals'):
    """Génère un boxplot pour la distribution des heures travaillées par semaine."""
    plt.figure(figsize=(8, 8))
    plt.boxplot(df['hours.per.week'], vert=True, patch_artist=True, boxprops=dict(facecolor='lightblue'))
    plt.title('Distribution des Heures Travaillées par Semaine', fontsize=16)
    plt.ylabel('Heures par semaine', fontsize=12)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.savefig(os.path.join(folder, 'boxplot_hours.png'))
    plt.close()
    print("-> Graphique 'boxplot_hours.png' sauvegardé.")

def create_scatter_plot(df, folder='visuals'):
    """Génère un nuage de points pour la relation entre l'âge et les heures travaillées."""
    plt.figure(figsize=(10, 6))
    plt.scatter(df['age'], df['hours.per.week'], alpha=0.5, color='green')
    plt.title("Relation entre l'Âge et les Heures Travaillées", fontsize=16)
    plt.xlabel("Âge", fontsize=12)
    plt.ylabel("Heures par semaine", fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.savefig(os.path.join(folder, 'scatterplot_age_hours.png'))
    plt.close()
    print("-> Graphique 'scatterplot_age_hours.png' sauvegardé.")

def create_line_chart(df, folder='visuals'):
    """Génère un graphique en ligne de l'évolution moyenne des heures travaillées par âge."""
    mean_hours_by_age = df.groupby('age')['hours.per.week'].mean()
    plt.figure(figsize=(12, 7))
    plt.plot(mean_hours_by_age.index, mean_hours_by_age.values, marker='o', linestyle='-', color='purple', markersize=4)
    plt.title("Moyenne des Heures Travaillées par Âge", fontsize=16)
    plt.xlabel("Âge", fontsize=12)
    plt.ylabel("Moyenne des heures par semaine", fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.savefig(os.path.join(folder, 'linechart_avg_hours_age.png'))
    plt.close()
    print("-> Graphique 'linechart_avg_hours_age.png' sauvegardé.")


def generate_visualizations(df):
    """Génère et sauvegarde toutes les visualisations demandées."""
    print("\n4. Génération des visualisations...")
    if df is None:
        return

    output_folder = 'visuals'
    
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    create_histogram(df, folder=output_folder)
    create_bar_chart(df, folder=output_folder)
    create_pie_chart(df, folder=output_folder)
    create_boxplot(df, folder=output_folder)
    create_scatter_plot(df, folder=output_folder)
    create_line_chart(df, folder=output_folder)

    print("\n-> Toutes les visualisations ont été générées dans le dossier '{}'.".format(output_folder))