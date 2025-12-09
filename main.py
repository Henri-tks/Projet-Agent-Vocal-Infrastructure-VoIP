from fastapi import FastAPI, Request, Response
from pydantic import BaseModel
import logging

app = FastAPI()
logging.basicConfig(level=logging.INFO)

# Simulation de la réponse XML pour un service comme Twilio
@app.post("/voice/incoming")
async def incoming_call(request: Request):
    form_data = await request.form()
    caller = form_data.get('From', 'Inconnu')
    logging.info(f"Appel entrant de : {caller}")
    
    # Réponse TwiML (XML standard pour VoIP)
    return Response(content="""
    <?xml version="1.0" encoding="UTF-8"?>
    <Response>
        <Say language="fr-FR">Bonjour, vous êtes en relation avec l'agent IA.</Say>
        <Record maxLength="30" />
    </Response>
    """, media_type="application/xml")

@app.get("/health")
def health_check():
    return {"status": "online", "service": "VoIP Agent"}