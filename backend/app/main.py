
from fastapi import FastAPI

app = FastAPI(title="LinkedIn Lead Intelligence Platform")

@app.get("/")
def home():
    return {"message":"LinkedIn Lead Intelligence Platform"}

@app.get("/leads")
def leads():
    return {
        "total_leads": 100,
        "high_priority": 15,
        "medium_priority": 40
    }
