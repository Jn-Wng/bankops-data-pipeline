from fastapi import FastAPI, HTTPException
import json
from pathlib import Path

# Initialize the API
app = FastAPI(
    title="BankOps API",
    description="API for banking incident management",
    version="1.0.0"
)

# Load incident data
DATA_PATH = Path(__file__).parent / "data" / "incidents.json"

with open(DATA_PATH, "r", encoding="utf-8") as file:
    incidents = json.load(file)


# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to BankOps API",
        "status": "running"
    }


# Get all incidents
@app.get("/incidents")
def get_incidents():
    return incidents


# Get an incident by ID
@app.get("/incidents/{incident_id}")
def get_incident(incident_id: str):

    for incident in incidents:
        if incident["incident_id"] == incident_id:
            return incident

    raise HTTPException(
        status_code=404,
        detail="Incident not found"
    )