# Deep Learning Prediction API 🚀

## Ce projet implémente une API de prédiction utilisant un modèle de Deep Learning avec FastAPI et une interface utilisateur avec Streamlit.

📂 Structure du projet
  deep-learning-TP/
      # API FastAPI pour les prédictions  
      
      # Interface utilisateur Streamlit   
      
      # Modèle de deep learning entraîné   
      
      # Scaler utilisé pour normaliser les données 
      
      # Dépendances Python  
      
      # Documentation du projet
⚙️ Installation

Cloner le projet ou télécharger les fichiers.

Créer un environnement virtuel (optionnel mais recommandé):

python -m venv venv

Activer l'environnement virtuel :

Windows

venv\Scripts\activate

Linux / Mac

source venv/bin/activate

Installer les dépendances :

pip install -r requirements.txt

Ou installer manuellement :

pip install fastapi uvicorn streamlit tensorflow scikit-learn joblib requests
▶️ Lancer l'API

Dans un terminal :

uvicorn api:app --reload

L’API sera accessible sur :

http://127.0.0.1:8000

Documentation interactive :

http://127.0.0.1:8000/docs
💻 Lancer l'application Streamlit

Dans un deuxième terminal :

streamlit run app_streamlit.py

L'application sera disponible sur :

http://localhost:8501
🔁 Fonctionnement du système

L'utilisateur saisit les données dans l'interface Streamlit.

Streamlit envoie une requête POST à l’API FastAPI (/predict).

L’API charge le modèle de Deep Learning et le scaler.

Le modèle effectue la prédiction.

Le résultat est renvoyé à Streamlit et affiché à l'utilisateur.

🧠 Technologies utilisées

Python

FastAPI

Streamlit

TensorFlow / Keras

Scikit-learn

Joblib

Requests

📌 Auteur

Projet réalisé dans le cadre d'un TP de Deep Learning.
