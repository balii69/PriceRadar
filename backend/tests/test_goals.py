from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_goals_cut():
    payload = {
        "sex":"male","age":18,"height_cm":180,"weight_kg":71,
        "activity":"moderate","goal":"cut"
    }
    r = client.post("/goals", json=payload)
    assert r.status_code == 200
    body = r.json()
    assert "kcal" in body and "protein_g" in body
    assert body["protein_g"] > 0
