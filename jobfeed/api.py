"""FastAPI wrapper around the fresher job feed."""
from functools import lru_cache
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException, Query, Response

from .feed import build_index, load, search_index

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"

app = FastAPI(title="Fresher Job Feed")


@lru_cache(maxsize=1)
def _jobs():
    return load(str(DATA_PATH))


@lru_cache(maxsize=1)
def _index():
    return build_index(_jobs())


def _clean_query(q):
    return " ".join(q.split()) if q else None


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/jobs")
def jobs(
    response: Response,
    city: Optional[str] = Query(None, max_length=60, description="City or alias, case-insensitive"),
    q: Optional[str] = Query(None, max_length=120, description="Title search, at least 3 characters"),
    fresher_only: bool = True,
    limit: Optional[int] = Query(None, ge=1, le=200, description="Optional page size"),
    offset: int = Query(0, ge=0, description="Optional number of results to skip"),
):
    query = _clean_query(q)
    if query and len(query) < 3:
        raise HTTPException(status_code=422, detail="q must be at least 3 characters")

    results = search_index(_index(), city=city, role_contains=query, fresher_only=fresher_only)
    response.headers["X-Total-Count"] = str(len(results))
    if offset:
        results = results[offset:]
    if limit is not None:
        results = results[:limit]
    return results
