import uuid
import pytest
import random
from fastapi.testclient import TestClient

from src.main import app

REGION_IDS = [
    "01KW27EXTWSNWBF36PJAT8RTHS",
    "01KW27EXYXSR7MGKCPDMHPQJCV",
    "01KW27EY4QVNE2ABBF1SKAYD7X",
    "01KW27EYAH70CTJYD9RCHE2XXR",
    "01KW27EYGDXTAJJ05XPZF8Q3Y8"
]

def random_region_id() -> str:
    return random.choice(REGION_IDS)

@pytest.fixture 
def client(): 
    with TestClient(app) as c: 
        yield c

@pytest.fixture
def team_payload() -> dict:
    """Payload mínimo válido para crear un team."""
    return {
        "name": f"test_team_{uuid.uuid4().hex[:8]}",
        "country": random_region_id(),
        "tag": "TAG",
        "logo_url": "url muy copada",
    }


@pytest.fixture
def created_team(team_payload, client) -> dict:
    """Crea un team y devuelve la respuesta; útil para tests que necesitan un ID."""
    response = client.post("/api/v1/teams/", json=team_payload)
    assert response.status_code == 201, f"Setup falló: {response.text}"
    return response.json()


class TestCreateTeam:
    # prueba el endpoint de post con todos los atributos
    def test_create_team_success(self, team_payload, client):
        # prueba el endpoint de post con todos los atributos
        response = client.post("/api/v1/teams/", json=team_payload)
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == team_payload["name"]
        assert data["status"] == "ACTIVE"
        assert "id" in data 

    # prueba el endpoint de post sin los atributos opcionales
    def test_create_team_without_optional_fields(self, client):
        payload = {
            "name": f"test_team_{uuid.uuid4().hex[:8]}",
            "country": random_region_id(),
        }
        response = client.post("/api/v1/teams/", json=payload)
        assert response.status_code == 201
        data = response.json()
        assert data["status"] == "ACTIVE"
        assert data["name"] == payload["name"]

    # prueba el endpoint de post sin el name, lanza error
    def test_create_team_missing_required_field(self, team_payload, client):
        payload = team_payload.copy()
        del payload["name"]
        response = client.post("/api/v1/teams/", json=payload)
        assert response.status_code == 422   # Unprocessable Entity

    # prueba el endpoint de post con name vacio, lanza error
    def test_create_team_empty_name(self, team_payload, client):
        payload = {**team_payload, "name": ""}
        response = client.post("/api/v1/teams/", json=payload)
        assert response.status_code == 422

    def test_create_team_returns_timestamps(self, team_payload, client):
        # prueba el endpoint de post sin los atributos opcionales
        response = client.post("/api/v1/teams/", json=team_payload)
        data = response.json()
        assert "created_at" in data
        assert "updated_at" in data


class TestGetAllTeams:
    # prueba el endpoint de getall si devuelve lo que tiene hasta ahora
    def test_get_all_returns_list(self, client):
        response = client.get("/api/v1/teams/")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, dict)
        assert "teams" in data
        assert isinstance(data["teams"], list)

    # prueba el endpoint de getall si contiene lo que fue creado por created_team
    def test_get_all_contains_created_team(self, created_team, client):
        response = client.get("/api/v1/teams/")
        teams = response.json()["teams"]
        ids = [t["id"] for t in teams]
        assert created_team["id"] in ids

    # prueba el endpoint de getall si devuelve todos los campos correspondientes del dto
    def test_get_all_team_fields(self, created_team, client):
        response = client.get("/api/v1/teams/")
        teams = response.json()["teams"]
        print(response.json())
        team = next((p for p in teams if p["id"] == created_team["id"]), None)
        assert team is not None
        for field in ("id", "name", "country", "tag", "logo_url", "status"):
            assert field in team


class TestGetTeamById:
    # prueba el endpoint de get si devuelve lo que fue creado por created_team con su respectivo id
    def test_get_team_by_id_success(self, created_team, client):
        team_id = created_team["id"]
        response = client.get(f"/api/v1/teams/{team_id}")
        assert response.status_code == 200
        assert response.json()["id"] == team_id

    # prueba el endpoint de get si falla al consultar un id que no existe
    def test_get_team_by_id_not_found(self, client):
        response = client.get("/api/v1/teams/id-que-no-existe-99999")
        assert response.status_code == 404

    # prueba el endpoint de get si contiene ciertos campos que fueron creados por created_team
    def test_get_team_by_id_returns_correct_data(self, created_team, client):
        response = client.get(f"/api/v1/teams/{created_team['id']}")
        data = response.json()
        assert data["name"] == created_team["name"]
        assert data["country"] == created_team["country"]
        assert data["tag"] == created_team["tag"]


# ─── Actualización ────────────────────────────────────────────────────────────

class TestUpdateTeam:
    # prueba el endpoint de patch para actualizar 3 atributos
    def test_update_team_by_id_success(self, created_team, client):
        team_id = created_team["id"]
        update_payload = {
            "status": "INACTIVE", 
            "logo_url": "logo_url modificado",
            "tag": "otro tag",
        }
        response = client.patch(f"/api/v1/teams/{team_id}", json=update_payload)
        print(response.status_code)
        print(response.json())
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "INACTIVE"
        assert data["logo_url"] == "logo_url modificado"
        assert data["tag"] == "otro tag"

    # prueba el endpoint de patch para actualizar un team con id inexistente, lanza error
    def test_update_team_by_id_not_found(self, client):
        response = client.patch("/api/v1/teams/id-8382heds", json={"status": "INACTIVE"})
        assert response.status_code == 404

    # prueba el endpoint de patch para actualizar el status BANNED a SUSPENDED, lanza error
    def test_update_team_discontinued_to_inactive_raises_error(self, created_team, client):
        team_id = created_team["id"]
        # primero pasar a BANNED
        client.patch(f"/api/v1/teams/{team_id}", json={"status": "BANNED"})
        # luego intentar pasar a SUSPENDED
        response = client.patch(f"/api/v1/teams/{team_id}", json={"status": "SUSPENDED"})
        assert response.status_code == 422

    # prueba el endpoint de patch para actualizar y ver si update_at es mayor
    def test_update_team_updates_updated_at(self, created_team, client):
        team_id = created_team["id"]
        original_updated_at = created_team["updated_at"]
        client.patch(f"/api/v1/teams/{team_id}", json={"description": "Nueva descripcion"})
        response = client.get(f"/api/v1/teams/{team_id}")
        new_updated_at = response.json()["updated_at"]
        # updated_at debe haber cambiado (o ser igual si es muy rápido — depende)
        assert new_updated_at >= original_updated_at

    # prueba el endpoint de patch al actualizar a un status que no existe
    def test_update_team_invalid_status(self, created_team, client):
        response = client.patch(f"/api/v1/teams/{created_team['id']}", json={"status": "INVALID"})
        assert response.status_code == 422


# ─── Eliminación ─────────────────────────────────────────────────────────────

class TestDeleteTeam:
    # prueba el endpoint de delete 
    def test_delete_team_by_id_success(self, team_payload, client):
        # crear team exclusivo para este test
        create_resp = client.post("/api/v1/teams/", json=team_payload)
        team_id = create_resp.json()["id"]

        # eliminarlo segun el id
        delete_resp = client.delete(f"/api/v1/teams/{team_id}")
        assert delete_resp.status_code == 204

        # verificar que ya no existe
        get_resp = client.get(f"/api/v1/teams/{team_id}")
        assert get_resp.status_code == 404

    # prueba el endpoint de delete con un id inexistente
    def test_delete_team_by_id_not_found(self, client):
        response = client.delete("/api/v1/teams/id-inexistente-jeje")
        assert response.status_code == 404

    # prueba el endpoint de delete 2 veces para ver si se elimino a la primera, si sale a la segunda tambien esta mal
    def test_delete_team_by_id_idempotent(self, team_payload, client):
        create_resp = client.post("/api/v1/teams/", json=team_payload)
        team_id = create_resp.json()["id"]
        client.delete(f"/api/v1/teams/{team_id}")
        second_delete = client.delete(f"/api/v1/teams/{team_id}")
        assert second_delete.status_code == 404
