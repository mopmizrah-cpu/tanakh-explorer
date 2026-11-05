"""The public multi-user site (TANAKH_PUBLIC=1, automatic on Vercel)."""

import pytest

from tanakh_explorer import config


@pytest.fixture()
def public_client(corpus, monkeypatch):
    from fastapi.testclient import TestClient
    from tanakh_explorer.api.app import app
    monkeypatch.setattr(config, "PUBLIC", True)
    return TestClient(app)


def test_public_site_keeps_no_shared_state(public_client):
    c = public_client
    assert c.get("/api/meta").json()["public"] is True
    r = c.post("/api/search/letters", json={"query": "שלום", "unit": "words", "limit": 1}).json()
    assert r["total"] > 0 and "history_id" not in r  # history stays in the visitor's browser
    assert c.post("/api/custom-methods", json={"slug": "x", "name_he": "x", "values": {}}).status_code == 403
    assert c.post("/api/validation/run").status_code == 403
    assert c.post("/api/scan/start", json={"query": "שלום"}).status_code == 403


def test_public_scans_are_synchronous_and_bounded(public_client):
    c = public_client
    job = c.post("/api/scan/run", json={"query": "תורה", "unit": "letters", "skip_min": 1, "skip_max": 30}).json()
    assert job["status"] == "done" and job["result"]["complete"] and job["result"]["skips_checked"] == 30
    too_big = c.post("/api/scan/run", json={"query": "שלום", "variable": True, "skip_min": 1, "skip_max": 200})
    assert too_big.status_code == 400
    v = c.post("/api/scan/run", json={"query": "שלום", "variable": True, "skip_min": 1, "skip_max": 5}).json()
    assert v["status"] == "done" and v["result"]["complete"]
