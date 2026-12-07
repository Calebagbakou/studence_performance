from pathlib import Path
import os
import pandas as pd
import joblib
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "modele.pkl"
model = joblib.load(MODEL_PATH)

app = FastAPI(
    title="API de prediction de note finale d'un étudiant",
    description="API utilisant un modèle Machine Learning (Regression) ppour predire la note finale à partir des notes précedentes et de certaines autres caractéristiques",
    version="1.0.0"
)

# Les Données attendues  pour la prédiction 
class Donnees(BaseModel):
    taille_famille: str
    parents_cohabitent: str
    education_mere: int
    education_pere: int
    profession_mere: str
    profession_pere: str
    responsable_legal: str
    temps_trajet: int
    temps_etude: int
    echecs_precedents: int
    soutien_scolaire: str
    soutien_familial: str
    cours_payants: str
    activites_extrascolaires: str
    ecole_maternelle: str
    souhaite_etudes_superieures: str
    acces_internet: str
    relation_amoureuse: str
    relations_familiales: int
    temps_libre: int
    sorties_amis: int
    alcool_semaine: int
    alcool_weekend: int
    sante: int
    absences: int
    note_periode_1: int
    note_periode_2: int
    sexe: str
    age: int

@app.get("/")
def accueil():
    return {
        "message" : "Bienvenue sur l'API de prédiction de note finale d'un étudiant. Pour effectuer une prédiction, veuillez envoyer une requête POST à l'endpoint /predict avec les données nécessaires."
    }
@app.post("/predict")
def predict(donnees: Donnees):
    try:
        # Convertir les données en DataFrame
        data = pd.DataFrame([donnees.model_dump()])
        
        # Effectuer la prédiction
        prediction = model.predict(data)
        
        return {"note_finale_predite": prediction[0]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    
    
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500",
        "https://calebagbakou.github.io",
    ],
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)