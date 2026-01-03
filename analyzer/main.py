from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware # <--- NEW IMPORT
from analyzer.api import ingest
from analyzer.db.database import init_db

app = FastAPI(title="WolfShield Analyzer")

# --- NEW: ALLOW FRONTEND CONNECTION ---
origins = [
    "http://localhost:5173",  # React Dev Server
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# --------------------------------------

@app.on_event("startup")
def on_startup():
    init_db()

app.include_router(ingest.router, prefix="/api")

@app.get("/")
def health_check():
    return {"status": "active", "system": "WolfShield"}