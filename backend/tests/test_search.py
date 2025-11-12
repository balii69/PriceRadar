from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_search_returns_items():
    r = client.get("/search", params={"q":"csirkemell"})
    assert r.status_code == 200
    items = r.json()["items"]
    assert isinstance(items, list)
