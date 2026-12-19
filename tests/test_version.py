from fastapi.testclient import TestClient

from app.main import app


def test_get_version() -> None:
    with TestClient(app) as client:
        response = client.get("/version")

    assert response.status_code == 200
    assert response.json() == {"version": "1.0"}
