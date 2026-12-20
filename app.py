# app.py - The Web API (Drug Discovery Version)

from fastapi import FastAPI
from optimizer import optimize_molecule

app = FastAPI(title="Quantum Drug Discovery System (VQE)")

@app.post("/discover-drug")
def solve():
    # This triggers the quantum ball to roll down the energy hill!
    answer = optimize_molecule()
    return answer

@app.get("/")
def home():
    return {"message": "Quantum VQE Drug Discovery Running - Use POST /discover-drug"}