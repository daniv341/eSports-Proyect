import uuid
import pytest
import random
from fastapi.testclient import TestClient

from src.main import app

GAME_IDS = [
    "01KW27VZS5GCB1DQPNYA99277C",
    "01KW27W00HQC62HNFVD55TB2HA",
    "01KW27W04V0CVK2F64W141ZTTF",
    "01KW27W0BB59PG8D2YS6CC8YDY",
    "01KW27W0N8C08EWYTVF9S8HFVX",
    "01KW27W0VK5602908SJW0XBF5R",
    "01KW27W18AGV4KSSESWKBM5PNE",
]

def random_game_id() -> str:
    return random.choice(GAME_IDS)

@pytest.fixture 
def client(): 
    with TestClient(app) as c: 
        yield c


@pytest.fixture
def tournament_payload() -> dict:
    """Payload mínimo válido para crear un tournament."""
    return {
        "name" : f"name: {uuid.uuid4().hex[:8]}",
        "game" : random_game_id(),
        "description" : "esta es una desription",
        "organizer" : "micael",
        "start_date" : "2023-05-12T00:00:00Z",
        "end_date" : "2023-07-12T00:00:00Z",
        "prize_pool" : 100000
    }


@pytest.fixture
def created_tournament(tournament_payload: dict, client) -> dict:
    """Crea un tournament y devuelve la respuesta; útil para tests que necesitan un ID."""
    response = client.post("/api/v1/tournaments/", json=tournament_payload)
    assert response.status_code == 201, f"Setup falló: {response.text}"
    return response.json()


class TestCreateTournament:
    def test_create_tournament_success(self, tournament_payload, client):
        # prueba el endpoint de post con todos los atributos
        response = client.post("/api/v1/tournaments/", json=tournament_payload)
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == tournament_payload["name"]
        assert data["status"] == "UPCOMING"
        assert "id" in data

    # prueba el endpoint de post sin los atributos opcionales
    def test_create_tournament_without_optional_fields(self, client):
        payload = {
            "name" : f"name: {uuid.uuid4().hex[:8]}",
            "game" : random_game_id(),
            "organizer" : "micael",
            "start_date" : "2023-05-12T00:00:00Z",
            "end_date" : "2023-07-12T00:00:00Z",
            "prize_pool" : 100000
        }
        response = client.post("/api/v1/tournaments/", json=payload)
        print(response.json())
        assert response.status_code == 201
        data = response.json()
        assert data["status"] == "UPCOMING"
        assert data["organizer"] == payload["organizer"]

    # prueba el endpoint de post sin el username, lanza error
    def test_create_tournament_missing_required_field(self, tournament_payload, client):
        payload = tournament_payload.copy()
        del payload["name"]
        response = client.post("/api/v1/tournaments/", json=payload)
        assert response.status_code == 422

    # prueba el endpoint de post con strat_date invalido, lanza error
    def test_create_tournament_invalid_date_format(self, tournament_payload, client):
        payload = {**tournament_payload, "start_date": "no-es-una-fecha"}
        response = client.post("/api/v1/tournaments/", json=payload)
        assert response.status_code == 422

    # prueba el endpoint de post con name vacio, lanza error
    def test_create_tournament_empty_name(self, tournament_payload, client):
        payload={**tournament_payload, "name": ""}
        response = client.post("/api/v1/tournaments/", json=payload)
        assert response.status_code == 422

    # prueba el endpoint de post si devuelve created_at y updated_at
    def test_create_tournament_returns_timestamps(self, tournament_payload, client):
        response = client.post("/api/v1/tournaments/", json=tournament_payload)
        data = response.json()
        assert "created_at" in data
        assert "updated_at" in data


class TestGetAllTournaments:
    # prueba el endpoint de getall si devuelve lo que tiene hasta ahora
    def test_get_all_returns_expected_shape(self, client):
        response = client.get("/api/v1/tournaments/")
        assert response.status_code == 200
        data = response.json()
        assert "tournaments" in data
        assert isinstance(data["tournaments"], list)

    # prueba el endpoint de getall si contiene lo que fue creado por created_tournament
    def test_get_all_contains_created_tournament(self, created_tournament, client):
        response = client.get("/api/v1/tournaments/")
        tournaments = response.json()["tournaments"]
        ids = [t["id"] for t in tournaments]
        assert created_tournament["id"] in ids

    # prueba el endpoint de getall si devuelve todos los campos correspondientes del dto
    def test_get_all_tournament_fields(self, created_tournament, client):
        response = client.get("/api/v1/tournaments/")
        tournaments = response.json()["tournaments"]
        tournament = next((t for t in tournaments if t["id"] == created_tournament["id"]), None)
        assert tournament is not None
        for field in ("id", "name", "game", "description", "organizer", "created_at", "updated_at"):
            assert field in tournament


class TestGetTournamentById:
    # prueba el endpoint de get si devuelve lo que fue creado por created_tournament con su respectivo id
    def test_get_tournament_by_id_success(self, created_tournament, client):
        tournament_id = created_tournament["id"]
        response = client.get(f"/api/v1/tournaments/{tournament_id}")
        assert response.status_code == 200
        assert response.json()["id"] == tournament_id

    # prueba el endpoint de get si falla al consultar un id que no existe
    def test_get_tournament_by_id_not_found(self, client):
        response = client.get("/api/v1/tournaments/id-que-no-existe-99999")
        assert response.status_code == 404

    # prueba el endpoint de get si contiene ciertos campos que fueron creados por created_tournament
    def test_get_tournament_by_id_returns_correct_data(self, created_tournament, client):
        response = client.get(f"/api/v1/tournaments/{created_tournament['id']}")
        data = response.json()
        assert data["name"] == created_tournament["name"]
        assert data["status"] == created_tournament["status"]
        assert data["organizer"] == created_tournament["organizer"]


class TestUpdateTournament:
    # prueba el endpoint de patch para actualizar 2 atributos
    def test_update_tournament_success(self, created_tournament, client):
        tournament_id = created_tournament["id"]
        update_payload = {
            "status": "ONGOING", 
            "prize_pool": 1736271.01,
            "description": "nueva description"
        }
        response = client.patch(f"/api/v1/tournaments/{tournament_id}", json=update_payload)
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ONGOING"
        assert data["prize_pool"] == 1736271.01
        assert data["description"] == "nueva description"

    # prueba el endpoint de patch para actualizar un tournament con id inexistente, lanza error
    def test_update_tournament_not_found(self, client):
        response = client.patch("/api/v1/tournaments/id-8382heds", json={"status": "SUSPENDED"})
        assert response.status_code == 404

    # prueba el endpoint de patch para actualizar el status UPCOMING a COMPLETED, lanza error
    def test_update_tournament_upcoming_to_completed_raises_error(self, created_tournament, client):
        tournament_id = created_tournament["id"]
        # intentar pasar a COMPLETED
        response = client.patch(f"/api/v1/tournaments/{tournament_id}", json={"status": "COMPLETED"})
        assert response.status_code == 422

    # prueba el endpoint de patch para actualizar el status UPCOMING a COMPLETED, lanza error
    def test_update_tournament_suspended_to_completed_raises_error(self, created_tournament, client):
        tournament_id = created_tournament["id"]
        # primero pasar a SUSPENDED
        client.patch(f"/api/v1/tournaments/{tournament_id}", json={"status": "SUSPENDED"})
        # luego intentar pasar a COMPLETED
        response = client.patch(f"/api/v1/tournaments/{tournament_id}", json={"status": "COMPLETED"})
        assert response.status_code == 422

    # prueba el endpoint de patch para actualizar el status ONGOING a UPCOMING, lanza error
    def test_update_tournament_ongoing_to_upcoming_raises_error(self, created_tournament, client):
        tournament_id = created_tournament["id"]
        # primero pasar a ONGOING
        client.patch(f"/api/v1/tournaments/{tournament_id}", json={"status": "ONGOING"})
        # luego intentar pasar a UPCOMING
        response = client.patch(f"/api/v1/tournaments/{tournament_id}", json={"status": "UPCOMING"})
        assert response.status_code == 422

    # prueba el endpoint de patch para actualizar el status COMPLETED a CANCELLED, lanza error
    def test_update_tournament_completed_to_cancelled_raises_error(self, created_tournament, client):
        tournament_id = created_tournament["id"]
        # primero pasar a COMPLETED
        client.patch(f"/api/v1/tournaments/{tournament_id}", json={"status": "COMPLETED"})
        # luego intentar pasar a CANCELLED
        response = client.patch(f"/api/v1/tournaments/{tournament_id}", json={"status": "CANCELLED"})
        assert response.status_code == 422

    # prueba el endpoint de patch para actualizar el status CANCELLED a SUSPENDED, lanza error
    def test_update_tournament_completed_to_cancelled_raises_error(self, created_tournament, client):
        tournament_id = created_tournament["id"]
        # primero pasar a CANCELLED
        client.patch(f"/api/v1/tournaments/{tournament_id}", json={"status": "CANCELLED"})
        # luego intentar pasar a SUSPENDED
        response = client.patch(f"/api/v1/tournaments/{tournament_id}", json={"status": "SUSPENDED"})
        assert response.status_code == 422

    # prueba el endpoint de patch para actualizar y ver si update_at es mayor
    def test_update_tournament_updates_updated_at(self, created_tournament, client):
        tournament_id = created_tournament["id"]
        original_updated_at = created_tournament["updated_at"]
        client.patch(f"/api/v1/tournaments/{tournament_id}", json={"description": "Nueva descripcion"})
        response = client.get(f"/api/v1/tournaments/{tournament_id}")
        new_updated_at = response.json()["updated_at"]
        # updated_at debe haber cambiado (o ser igual si es muy rápido — depende)
        assert new_updated_at >= original_updated_at

    # prueba el endpoint de patch al actualizar a un status que no existe
    def test_update_tournament_invalid_status(self, created_tournament, client):
        response = client.patch(f"/api/v1/tournaments/{created_tournament['id']}", json={"status": "INVALID"})
        assert response.status_code == 422


class TestDeleteTournament:
    # prueba el endpoint de delete 
    def test_delete_tournament_success(self, tournament_payload, client):
        create_resp = client.post("/api/v1/tournaments/", json=tournament_payload)
        tournament_id = create_resp.json()["id"]

        delete_resp = client.delete(f"/api/v1/tournaments/{tournament_id}")
        assert delete_resp.status_code == 204

        get_resp = client.get(f"/api/v1/tournaments/{tournament_id}")
        assert get_resp.status_code == 404

    # prueba el endpoint de delete con un id inexistente
    def test_delete_tournament_not_found(self, client):
        response = client.delete("/api/v1/tournaments/id-inexistente-jeje")
        assert response.status_code == 404

    # prueba el endpoint de delete 2 veces para ver si se elimino a la primera, si sale a la segunda tambien esta mal
    def test_delete_tournament_idempotency(self, tournament_payload, client):
        create_resp = client.post("/api/v1/tournaments/", json=tournament_payload)
        tournament_id = create_resp.json()["id"]
        client.delete(f"/api/v1/tournaments/{tournament_id}")
        second = client.delete(f"/api/v1/tournaments/{tournament_id}")
        assert second.status_code == 404
