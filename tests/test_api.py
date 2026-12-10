from fastapi.testclient import TestClient

from jobfeed.api import app
from jobfeed.feed import is_fresher, normalize_city

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_jobs_returns_fresher_only_sorted_newest_first():
    response = client.get("/jobs")
    assert response.status_code == 200
    body = response.json()
    assert isinstance(body, list) and body
    assert all(is_fresher(j) for j in body)
    dates = [j["posted_on"] for j in body]
    assert dates == sorted(dates, reverse=True)


def test_jobs_city_filter_uses_normalized_city():
    response = client.get("/jobs", params={"city": "bangalore"})
    assert response.status_code == 200
    body = response.json()
    assert body
    assert all(normalize_city(j["city"]) == "Bengaluru" for j in body)


def test_jobs_query_filters_title_case_insensitively():
    response = client.get("/jobs", params={"q": "analyst"})
    assert response.status_code == 200
    body = response.json()
    assert body
    assert all("analyst" in j["title"].lower() for j in body)


def test_jobs_can_include_non_freshers():
    fresher = client.get("/jobs").json()
    everything = client.get("/jobs", params={"fresher_only": "false"}).json()
    assert len(everything) >= len(fresher)
    assert any(not is_fresher(j) for j in everything)
