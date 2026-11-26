# 🎙️ AI Voice Agent & VoIP Infrastructure

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Docker](https://img.shields.io/badge/docker-ready-green)
![Python](https://img.shields.io/badge/python-3.9+-yellow)

## 📋 Description
Prototype (MVP) d'un webhook VoIP : une API REST (FastAPI) conteneurisée avec Docker, qui reçoit des appels entrants via un fournisseur de télécoms (ex : Twilio) et répond en TwiML.

Projet d'apprentissage. C'est la base d'un futur agent vocal IA, qui n'est pas encore implémenté.

## 🚀 Stack Technique
* **Core:** Python 3.9
* **API Framework:** FastAPI (Asynchrone pour la performance)
* **Infrastructure:** Docker & Docker Compose
* **Protocole:** XML/TwiML pour la signalisation VoIP

## 🛠️ Installation & Démarrage

### Prérequis
* Docker installé sur la machine.
* (Optionnel) Python 3.9+ pour l'exécution locale sans conteneur.

### Méthode 1 : Démarrage via Docker (Recommandé)

1.  **Construire l'image Docker :**
    Cette commande crée l'environnement isolé avec toutes les dépendances.
    ```bash
    docker build -t voip-agent-ai .
    ```

2.  **Lancer le conteneur :**
    Le service sera accessible sur le port `8000`.
    ```bash
    docker run -d -p 8000:8000 --name voip-agent-instance voip-agent-ai
    ```

3.  **Vérifier que le service tourne :**
    ```bash
    docker ps
    ```

### Méthode 2 : Démarrage Local (Dev)

```bash
pip install -r requirements.txt
uvicorn main:app --reload
