import logging
from pathlib import Path

import psycopg
from fastapi import FastAPI, HTTPException

logger = logging.getLogger("uvicorn.error")

app = FastAPI(
    title="IT Incident Management",
    version="1.0.0"
)


def get_connection():
    password = Path("/run/secrets/db_password").read_text().strip()

    return psycopg.connect(
        host="db",
        dbname="gestion_it",
        user="app_user",
        password=password,
        connect_timeout=3,
    )


@app.get("/")
def home():
    return {
        "application": "IT Incident Management",
        "status": "running"
    }


@app.get("/api/health")
def health():
    return {"status": "healthy"}


@app.get("/api/db-health")
def database_health():
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1")
                result = cur.fetchone()

        return {"database": "connected", "result": result[0]}

    except Exception:
        logger.exception("Connexion PostgreSQL impossible")
        raise HTTPException(status_code=503, detail="database unavailable")
