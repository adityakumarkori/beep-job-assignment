from jobfeed.feed import search, normalize_city, is_fresher


def job(title, city, experience, posted_on="2026-11-20", company="Acme"):
    return {
        "id": title,
        "title": title,
        "company": company,
        "city": city,
        "experience": experience,
        "posted_on": posted_on,
        "url": f"https://x/{title}",
    }


def test_search_returns_original_records_without_mutating_city():
    jobs = [job("Data Analyst", "bangalore", "Fresher")]
    result = search(jobs, city="bangalore")
    assert result[0]["city"] == "bangalore"
    assert result[0] is jobs[0]


def test_search_city_matches_aliases_and_case():
    jobs = [
        job("A", "bangalore", "Fresher"),
        job("B", "Bengaluru", "Fresher"),
        job("C", "Pune", "Fresher"),
    ]
    result = search(jobs, city="BANGALORE")
    assert {j["title"] for j in result} == {"A", "B"}
    assert all(normalize_city(j["city"]) == "Bengaluru" for j in result)


def test_search_role_contains_is_case_insensitive_substring():
    jobs = [
        job("Data Analyst", "Pune", "Fresher"),
        job("DATA ANALYST II", "Pune", "Fresher"),
        job("Backend Developer", "Pune", "Fresher"),
    ]
    result = search(jobs, role_contains="analyst")
    assert {j["title"] for j in result} == {"Data Analyst", "DATA ANALYST II"}


def test_search_fresher_only_filters_and_can_be_disabled():
    jobs = [
        job("Junior", "Pune", "0-2 yrs"),
        job("Senior", "Pune", "5+ years"),
        job("Mid", "Pune", "2+ years"),
    ]
    fresher = search(jobs)
    assert {j["title"] for j in fresher} == {"Junior"}

    everything = search(jobs, fresher_only=False)
    assert {j["title"] for j in everything} == {"Junior", "Senior", "Mid"}
    assert all(is_fresher(j) for j in fresher)


def test_search_sorted_newest_first():
    jobs = [
        job("Old", "Pune", "Fresher", posted_on="2026-11-01"),
        job("New", "Pune", "Fresher", posted_on="2026-11-30"),
        job("Mid", "Pune", "Fresher", posted_on="2026-11-15"),
    ]
    result = search(jobs)
    assert [j["title"] for j in result] == ["New", "Mid", "Old"]


def test_search_uses_existing_dedupe_rule():
    jobs = [
        job("Data Analyst", "Pune", "Fresher"),
        job("DATA ANALYST", "pune", "Fresher"),
    ]
    assert len(search(jobs)) == 1


def test_search_does_not_mutate_input():
    jobs = [job("Data Analyst", "bangalore", "Fresher")]
    snapshot = [dict(j) for j in jobs]
    search(jobs, city="bangalore", role_contains="analyst")
    assert jobs == snapshot
