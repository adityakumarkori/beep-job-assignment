# Notes

- Bug 1: `min_years` used the last number (`nums[-1]`), so "0-2 yrs" looked like 2 yrs and freshers were dropped. Now uses the minimum number.
- Bug 2: `normalize_city` looked up aliases case-sensitively, so "Bangalore" never became "Bengaluru". Now lowercases the key before lookup.
- Bug 3: `dedupe` compared raw company/title/city, so case-only duplicates survived. Now compares case-insensitive values with normalized city (same rule, just normalized).
- Added `search(jobs, city=None, role_contains=None, fresher_only=True)` returning original records, newest first, reusing the existing dedupe.
- Added a FastAPI `GET /jobs` endpoint and `GET /health`; jobs loaded once from `data/jobs.json`.
- Fresher eligibility re-checked against all 10 experience formats in the dataset; counts rose from 160 to 224 fresher posts.
- Frontend track intentionally not built.
- Discarded: URL/tracking-param stripping — existing dedupe key excludes URLs, so it was unnecessary.
