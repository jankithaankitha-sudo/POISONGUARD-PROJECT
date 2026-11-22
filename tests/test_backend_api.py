import pytest

from backend.app import app, PROJECT_STATE


@pytest.fixture
def client():
    app.config["TESTING"] = True
    PROJECT_STATE.clear()

    with app.test_client() as test_client:
        yield test_client

    PROJECT_STATE.clear()


def test_backend_health(client):
    response = client.get("/api/health")

    assert response.status_code == 200

    data = response.get_json()

    assert data["status"] == "healthy"
    assert data["backend"] == "Flask"


def test_poisoning_requires_baseline(client):
    response = client.post("/api/poisoning")

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_poison_detection_requires_attack(client):
    response = client.post("/api/poison-detection")

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_backdoor_requires_baseline(client):
    response = client.post("/api/backdoor")

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_backdoor_detection_requires_attack(client):
    response = client.post("/api/backdoor-detection")

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_mitigation_requires_detection(client):
    response = client.post("/api/mitigate")

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_model_integrity_endpoint(client):
    response = client.get("/api/model-integrity")

    assert response.status_code == 200

    data = response.get_json()

    assert data["status"] in ["verified", "not_available"]
