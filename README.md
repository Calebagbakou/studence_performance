# Student Performance

Projet d'analyse des résultats scolaires et de prédiction de la note finale d'un élève. Le modèle estime une note sur 20 à partir de son profil, de son parcours et de ses notes des deux premières périodes.

## Contenu du projet

- `student.ipynb` : exploration des données, préparation des variables et entraînement de modèles de régression. Le notebook utilise actuellement `student-por.csv`.
- `student-mat.csv` et `student-por.csv` : données des cours de mathématiques et de portugais, séparées par matière.
- `student-merge.R` : rapproche les élèves présents dans les deux fichiers à partir de caractéristiques communes. Il s'agit d'une jointure, pas d'un empilement de toutes les lignes.
- `student.txt` : description des variables du jeu de données.
- `backend/` : API FastAPI, interface web et modèle sérialisé utilisé par l'API (`backend/modele.pkl`).
- `requirements.txt` : dépendances Python principales.

## Installation

Depuis la racine du projet, dans PowerShell :

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install pandas numpy scikit-learn joblib fastapi uvicorn matplotlib seaborn notebook
```

Si PowerShell bloque l'activation de l'environnement, ouvrez un terminal où l'activation est autorisée ou utilisez directement `.\venv\Scripts\python.exe` à la place de `python`.

## Lancer l'application

Dans un premier terminal, depuis la racine du projet, démarrez l'API :

```powershell
cd backend
python -m uvicorn app:app --reload
```

L'API est disponible à `http://127.0.0.1:8000` et sa documentation interactive à `http://127.0.0.1:8000/docs`.

Dans un deuxième terminal, depuis la racine du projet, servez l'interface web :

```powershell
python -m http.server 5500
```

Ouvrez ensuite `http://localhost:5500`. L'interface envoie les données du formulaire à l'API locale pour afficher une estimation. La page est à la racine du dépôt et charge ses fichiers CSS et JavaScript depuis `backend/`.

GitHub Pages peut publier l'interface statique, mais n'exécute pas l'API Python. Les prédictions ne fonctionneront donc pas sur le site publié tant que l'API n'est pas hébergée séparément et que l'adresse appelée par l'interface ainsi que la configuration CORS ne sont pas adaptées.

## Utiliser le notebook

Depuis la racine du projet, ouvrez `student.ipynb` dans VS Code ou Jupyter et exécutez les cellules dans l'ordre. Le notebook charge `student-por.csv` avec le séparateur `;`. À la fin, il enregistre le pipeline entraîné dans `modele.pkl`, dans le répertoire courant.

L'API charge le modèle situé dans `backend/modele.pkl`. Si vous souhaitez utiliser le modèle que vous venez d'entraîner, copiez le fichier généré vers cet emplacement avant de redémarrer l'API :



## À propos des deux fichiers CSV

Les fichiers contiennent des colonnes correspondantes, mais certains élèves sont présents dans les deux. Les empiler donne des lignes par élève et par matière, et non autant d'élèves distincts. Le notebook utilise actuellement les données de portugais uniquement ; le script R sert à associer les élèves communs entre les deux fichiers.
