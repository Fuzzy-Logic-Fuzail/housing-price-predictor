from fastapi.testclient import TestClient
from califor import app

client = TestClient(app)

def test_predict_returns_number():
    response = client.post("/predict", json={"age": 30})
    assert response.status_code == 200
    assert isinstance(response.json()["prediction"], float)
