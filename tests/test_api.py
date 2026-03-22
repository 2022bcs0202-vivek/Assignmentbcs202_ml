from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_prediction():
    response = client.post(
        "/predict-risk",
        json={
            "tenure": 10,
            "MonthlyCharges": 50.0,
            "TotalCharges": 500.0
        }
    )
    assert response.status_code == 200