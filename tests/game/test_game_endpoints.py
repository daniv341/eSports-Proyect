import pytest
from datetime import datetime, timezone
import uuid
from fastapi.testclient import TestClient

from src.main import app

@pytest.fixture 
def client(): 
    with TestClient(app) as c: 
        yield c

@pytest.fixture #datos reutilizables
def game_payload() -> dict:
    """Payload mínimo válido para crear un juego."""
    return {
        "title": f"jueguito: {uuid.uuid4().hex[:10]}",
        "genre": "ACTION",
        "platform": "01KVXMF85WAV17M9AZ7NSDP9ND",
        "release_date": "2023-05-12T00:00:00Z",
        "publisher": "Nintendo",
        "developer": "Nintendo EPD",
        "description": "An epic adventure game."
    }


@pytest.fixture
def created_game(game_payload, client) -> dict:
    """Crea un juego y devuelve la respuesta; útil para tests que necesitan un ID."""
    # si sale el blanco en el json, post, status_code, ETC no importa, nose porque lo hace jeje
    response = client.post("/api/v1/games/", json=game_payload)
    assert response.status_code == 201, f"Setup falló: {response.text}"
    return response.json()

class TestCreateGame:
    # prueba el endpoint de post con todos los atributos
    def test_create_game_success(self, game_payload, client):
        response = client.post("/api/v1/games/", json=game_payload)
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == game_payload["title"]
        assert data["genre"] == "ACTION"
        assert data["status"] == "ACTIVE"
        assert "id" in data

    # prueba el endpoint de post sin los atributos opcionales
    def test_create_game_without_optional_fields(self, client):
        payload = {
            "title": "Prueba 1",
            "genre": "RPG",
            "platform": "01KVXMF85WAV17M9AZ7NSDP9ND",
            "release_date": "2020-01-01T00:00:00Z",
            "publisher": "UTN 1"
        }
        response = client.post("/api/v1/games/", json=payload)
        assert response.status_code == 201
        data = response.json()
        assert data["status"] == "ACTIVE"
        assert data["developer"] is None

    # prueba el endpoint de post sin el title, lanza error
    def test_create_game_missing_required_field(self, game_payload, client):
        payload = game_payload.copy()
        del payload["title"]
        response = client.post("/api/v1/games/", json=payload)
        assert response.status_code == 422   # Unprocessable Entity

    # prueba el endpoint de post con genre invalido, lanza error
    def test_create_game_invalid_genre(self, game_payload, client):
        payload = {**game_payload, "genre": "HORROR"}  # no existe en el enum
        response = client.post("/api/v1/games/", json=payload)
        assert response.status_code == 422

    # prueba el endpoint de post con release invalido, lanza error
    def test_create_game_invalid_date_format(self, game_payload, client):
        payload = {**game_payload, "release_date": "no-es-una-fecha"}
        response = client.post("/api/v1/games/", json=payload)
        assert response.status_code == 422

    # prueba el endpoint de post con title vacio, lanza error
    def test_create_game_empty_title(self, game_payload, client):
        payload = {**game_payload, "title": ""}
        response = client.post("/api/v1/games/", json=payload)
        assert response.status_code in (400, 422)

    # prueba el endpoint de post si devuelve created_at y updated_at
    def test_create_game_returns_timestamps(self, client):
        payload = {
            "title": "Prueba 2",
            "genre": "RPG",
            "platform": "01KVZT80P16PDEPV142KWC05S4",
            "release_date": "2001-01-19T00:00:00Z",
            "publisher": "Indie Studio"
        }
        response = client.post("/api/v1/games/", json=payload)
        data = response.json()
        assert "created_at" in data
        assert "updated_at" in data

class TestGetAllGames:
    # prueba el endpoint de getall si devuelve lo que tiene hasta ahora
    def test_get_all_returns_list(self, client):
        response = client.get("/api/v1/games/")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, dict)
        assert "games" in data
        assert isinstance(data["games"], list)

    # prueba el endpoint de getall si contiene lo que fue creado por created_game
    def test_get_all_contains_created_game(self, created_game, client):
        response = client.get("/api/v1/games/")
        games = response.json()["games"]
        ids = [g["id"] for g in games]
        assert created_game["id"] in ids

    # prueba el endpoint de getall si devuelve todos los campos correspondientes del dto
    def test_get_all_game_fields(self, created_game, client):
        response = client.get("/api/v1/games/")
        print(type(response.json()))
        print(response.json())
        games = response.json()["games"]
        game = next((g for g in games if g["id"] == created_game["id"]), None)
        assert game is not None
        for field in ("id", "title", "genre", "platform", "release_date", "publisher", "status"):
            assert field in game

class TestGetGameById:
    # prueba el endpoint de get si devuelve lo que fue creado por created_game con su respectivo id
    def test_get_game_by_id_success(self, created_game, client):
        game_id = created_game["id"]
        response = client.get(f"/api/v1/games/{game_id}")
        assert response.status_code == 200
        assert response.json()["id"] == game_id

    # prueba el endpoint de get si falla al consultar un id que no existe
    def test_get_game_by_id_not_found(self, client):
        response = client.get("/api/v1/games/id-que-no-existe-99999")
        assert response.status_code == 404

    # prueba el endpoint de get si contiene ciertos campos que fueron creados por created_game
    def test_get_game_by_id_returns_correct_data(self, created_game, client):
        response = client.get(f"/api/v1/games/{created_game['id']}")
        data = response.json()
        assert data["title"] == created_game["title"]
        assert data["genre"] == created_game["genre"]
        assert data["platform"] == created_game["platform"]