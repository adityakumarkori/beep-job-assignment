"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def _dedupe_key(job):
    return (
        job["company"].strip().casefold(),
        job["title"].strip().casefold(),
        normalize_city(job["city"]).casefold(),
    )

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = _dedupe_key(j)
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def build_index(jobs):
    """Normalize and dedupe once, sorted newest first, for repeated queries."""
    seen, entries = set(), []
    for j in jobs:
        k = _dedupe_key(j)
        if k in seen:
            continue
        seen.add(k)
        entries.append((
            j,
            normalize_city(j["city"]).casefold(),
            j["title"].casefold(),
            is_fresher(j),
        ))
    entries.sort(key=lambda e: e[0]["posted_on"], reverse=True)
    return entries

def search_index(index, city=None, role_contains=None, fresher_only=True):
    """Query a prebuilt index; keeps the same rules as search()."""
    target_city = normalize_city(city).casefold() if city else None
    role = role_contains.strip().casefold() if role_contains else None
    out = []
    for job, job_city, title, fresher in index:
        if fresher_only and not fresher:
            continue
        if target_city and job_city != target_city:
            continue
        if role and role not in title:
            continue
        out.append(job)
    return out

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs, keep original records, and return newest first."""
    return search_index(
        build_index(jobs),
        city=city,
        role_contains=role_contains,
        fresher_only=fresher_only,
    )
