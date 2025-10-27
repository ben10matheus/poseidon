from fastapi import FastAPI
from app.database import create_db_and_tables

app = FastAPI(title="Poseidon CRM")

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

@app.get("/")
def root():
    return {"msg": "Poseidon CRM — banco pronto 🌊"}
