# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## Backend API (FastAPI)

Install and run locally:

```
pip install -r requirements.txt
uvicorn jobfeed.api:app --reload
```

Endpoints (JSON, sorted newest first):

- `GET /health` → `{"status": "ok"}`
- `GET /jobs?city=Pune&q=analyst&fresher_only=true` → matching jobs (city is alias/case-insensitive, `q` matches the title, `fresher_only` defaults to `true`)
- `q` must be at least 3 characters when provided. When `limit` or `offset` is sent, pagination defaults to `limit=200`, `offset=0` and returns `{"total": 164, "limit": 200, "offset": 0, "data": [...]}`; without them `/jobs` returns a plain list with the unpaginated total in `X-Total-Count`.

```
curl "http://127.0.0.1:8000/jobs?city=Pune&q=analyst"
```

Deploy: `requirements.txt` and `Procfile` are included for Render/Railway/Heroku-style hosts (`uvicorn jobfeed.api:app`).
