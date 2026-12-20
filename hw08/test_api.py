from fastapi.testclient import TestClient
from hw08.api import app

client = TestClient(app)


def test_api(monkeypatch):
    monkeypatch.delenv("API_KEY", raising=False)
    assert client.get("/health").json()["status"] == "ok"
    assert client.post("/predict", json={"pixels": [2] * 64}).status_code == 422
    assert client.post("/predict", json={"pixels": [0] * 63}).status_code == 422
    monkeypatch.setenv("API_KEY", "demo")
    data = {"pixels": [0] * 64}
    assert client.post("/predict", json=data).status_code == 401
    assert (
        0
        <= client.post("/predict", json=data, headers={"X-API-Key": "demo"}).json()[
            "digit"
        ]
        <= 9
    )
