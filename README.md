# 🎙️ AI Voice Agent & VoIP Infrastructure

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Docker](https://img.shields.io/badge/docker-ready-green)
![Python](https://img.shields.io/badge/python-3.9+-yellow)

## 📋 Description
Ce projet implémente un **agent standardiste IA** capable de gérer des flux audio en temps réel via des protocoles VoIP. L'infrastructure repose sur une architecture conteneurisée (Docker) exposant une API REST (FastAPI) pour l'interfaçage avec des fournisseurs de télécoms (ex: Twilio, Nexmo).

L'objectif est d'assurer un traitement **low-latency** des webhooks d'appels entrants et de servir des réponses TWIML (TwiML Voice Response) dynamiques.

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