# Fresher Job Feed — Beep hiring task

A small Python job feed built from the 325 fictional posts in `data/jobs.json`. This submission follows the **backend track**: clean and dedupe the data, keep fresher-friendly roles, and expose search through a FastAPI API. The frontend track was intentionally not built.

## Run tests

```bash
pip install -r requirements.txt
python -m pytest -q
```

All **15 tests pass**.

## Run the API

```bash
uvicorn jobfeed.api:app --reload
```

OpenAPI docs: http://127.0.0.1:8000/docs

## Endpoints

- `GET /health` → `{"status": "ok"}`
- `GET /jobs` → fresher jobs, newest first
- `GET /jobs?city=Pune&q=analyst` → city + title search

### Query parameters

| Param | Default | Notes |
| --- | --- | --- |
| `city` | – | Case-insensitive; handles aliases such as Bangalore → Bengaluru, Gurgaon → Gurugram, Delhi → New Delhi, Navi Mumbai → Mumbai |
| `q` | – | Case-insensitive title substring; minimum 3 characters (`422` otherwise) |
| `fresher_only` | `true` | Set `false` to include all roles |
| `limit` | `200` | Page size, 1–200; applied when `limit` or `offset` is sent |
| `offset` | `0` | Results to skip |

### Response shape

- Without `limit`/`offset`: a JSON list, with the unpaginated total in `X-Total-Count`.
- With `limit`/`offset`: `{"total": 164, "limit": 200, "offset": 0, "data": [...]}`.

```bash
curl "http://127.0.0.1:8000/jobs?city=Pune&q=analyst"
curl "http://127.0.0.1:8000/jobs?limit=5&offset=0"
```

## Data

325 posts → 231 unique (company + title + normalized city) → 164 fresher posts. See `NOTES.md` for the bugs fixed and trade-offs.

## Deployment

`requirements.txt` and `Procfile` are included for Render/Railway/Heroku-style hosts. No live URL is included in this submission because no host account was available.
