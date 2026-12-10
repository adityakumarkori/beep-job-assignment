"""FastAPI wrapper around the fresher job feed."""
from functools import lru_cache
from pathlib import Path
from typing import Optional

from fastapi import FastAPI

from .feed import load, search

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"

app = FastAPI(title="Fresher Job Feed")


@lru_cache(maxsize=1)
def _jobs():
    return load(str(DATA_PATH))


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/jobs")
def jobs(
    city: Optional[str] = None,
    role: Optional[str] = None,
    fresher_only: bool = True,
):
    return search(_jobs(), city=city, role_contains=role, fresher_only=fresher_only)
