# app/main.py
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.db import pool


@asynccontextmanager
async def lifespan(app: FastAPI):
    pool.open()   # runs at startup
    yield
    pool.close()  # runs at shutdown


app = FastAPI(title="DevDocs Q&A", lifespan=lifespan)


@app.get("/health")
def health():
    return {"ok": True}


@app.get("/health/db")
def health_db():
    with pool.connection() as conn:
        count = conn.execute("SELECT count(*) FROM chunks").fetchone()[0]
    return {"chunks": count}