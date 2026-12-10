# Notes
- Bug 1: `min_years` used the last number (`nums[-1]`), so "0-2 yrs" looked like 2 yrs and freshers were dropped; now uses the minimum number.
- Bug 2: `normalize_city` looked up aliases case-sensitively, so "Bangalore" never became "Bengaluru"; now lowercases the lookup key.
- Bug 3: `dedupe` compared raw company/title/city, so case-only duplicates survived; now compares stripped, lowercased values with normalized city.
- Added `search(jobs, city=None, role_contains=None, fresher_only=True)` returning original records, newest first, reusing `dedupe`.
- Added FastAPI `GET /jobs` (`city`, `q`, `fresher_only`, `limit`, `offset`) and `GET /health`; `q` needs 3+ chars, index is cached, pagination defaults 200/0 and returns `{total, data}` (`X-Total-Count` on list responses), and the `q`/`role` mismatch that kept one test red is fixed.
- Data: 325 posts -> 231 unique -> 164 fresher posts (224 before dedupe).
- Discarded: URL/tracking-param stripping (dedupe key ignores URLs); frontend track intentionally not built (backend track chosen).
- Not deployed: no host account/credentials available, so there is no live URL.
- Verification: `python -m pytest -q` -> 15 passed.
