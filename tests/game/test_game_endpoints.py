import pytest
import uuid
import random
from fastapi.testclient import TestClient

from src.main import app

from src.game.domain.game import Genres

# muy probablemente debas cambiar esta lista ya que al testear los endpoints de platform debas ir eliminando la tabla, para cambiarla por completo basta con ia a la columna id de platform hacer click sobre el nombre de la columna luego ctrl c
PLATFORM_IDS = [
    "01KW27DNJ7RJAPNYWXZN9AD51P",
    "01KW27DNYHG9SYCMBTE1MV4DD0",
    "01KW27DPAR7DZHA137ZHMKAC9X"
]

#funcion que te entrega genre aleatorios
def random_genre() -> str:
    return random.choice(list(Genres)).value

#funcion que te entrega id_platform aleatorios
def random_platform_id() -> str:
    return random.choice(PLATFORM_IDS)

# esto crea un nuevo cliente por cada request
@pytest.fixture 
def client(): 
    with TestClient(app) as c: 
        yield c

@pytest.fixture #datos reutilizables
def game_payload() -> dict:
    """Payload mínimo válido para crear un juego."""
    return {
        "title": f"jueguito: {uuid.uuid4().hex[:10]}",
        "genre": random_genre(),
        "platform": random_platform_id(),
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
        assert data["genre"] == game_payload["genre"]
        assert data["status"] == "ACTIVE"
        assert "id" in data

    # prueba el endpoint de post sin los atributos opcionales
    def test_create_game_without_optional_fields(self, client):
        payload = {
            "title": "Prueba 1",
            "genre": "RPG",
            "platform": "01KW27DPAR7DZHA137ZHMKAC9X", #CAMBIAR CADA QUE ELIMINES PLATFORM !!!!!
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
        assert response.status_code == 422

    # prueba el endpoint de post si devuelve created_at y updated_at
    def test_create_game_returns_timestamps(self, client):
        payload = {
            "title": "Prueba 2",
            "genre": "RPG",
            "platform": "01KW27DPAR7DZHA137ZHMKAC9X", #CAMBIAR CADA QUE ELIMINES PLATFORM !!!!!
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


class TestUpdateGameById:
    # prueba el endpoint de patch para actualizar 2 atributos
    def test_update_game_by_id_success(self, created_game, client):
        game_id = created_game["id"]
        update_payload = {
            "status": "INACTIVE", 
            "description": "Descripción actualizada"
        }
        response = client.patch(f"/api/v1/games/{game_id}", json=update_payload)
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "INACTIVE"
        assert data["description"] == "Descripción actualizada"

    # prueba el endpoint de patch para actualizar un game con id inexistente, lanza error
    def test_update_game_by_id_not_found(self, client):
        response = client.patch("/api/v1/games/id-8382heds", json={"status": "INACTIVE"})
        assert response.status_code == 404

    # prueba el endpoint de patch para actualizar el status DISCONTINUED a INACTIVE, lanza error
    def test_update_game_discontinued_to_inactive_raises_error(self, created_game, client):
        game_id = created_game["id"]
        # primero pasar a DISCONTINUED
        client.patch(f"/api/v1/games/{game_id}", json={"status": "DISCONTINUED"})
        # luego intentar pasar a INACTIVE
        response = client.patch(f"/api/v1/games/{game_id}", json={"status": "INACTIVE"})
        assert response.status_code == 422

    # prueba el endpoint de patch para actualizar y ver si update_at es mayor
    def test_update_game_updates_updated_at(self, created_game, client):
        game_id = created_game["id"]
        original_updated_at = created_game["updated_at"]
        client.patch(f"/api/v1/games/{game_id}", json={"description": "Nueva descripcion"})
        response = client.get(f"/api/v1/games/{game_id}")
        new_updated_at = response.json()["updated_at"]
        # updated_at debe haber cambiado (o ser igual si es muy rápido — depende)
        assert new_updated_at >= original_updated_at

    # prueba el endpoint de patch al actualizar a un status que no existe
    def test_update_game_invalid_status(self, created_game, client):
        response = client.patch(f"/api/v1/games/{created_game['id']}", json={"status": "INVALID"})
        assert response.status_code == 422


class TestUpdateGameByTitle:
    # prueba el endpoint de patch by title para actualizar la descripcion
    def test_update_game_by_title_success(self, created_game, client):
        title = created_game["title"]
        response = client.patch(f"/api/v1/games/title/{title}", json={"description": "descripcion actualizada"}) 
        assert response.status_code == 200
        assert response.json()["description"] == "descripcion actualizada"

    # prueba el endpoint de patch by title para actualizar la plataforma de un title que no existe, lanza error
    def test_update_game_by_title_not_found(self, client):
        response = client.patch("/api/v1/games/title/TituloQueNoExiste", json={"description": "descripcion actualizada"}) # es de play 4
        assert response.status_code == 404


class TestDeleteGameById:
    # prueba el endpoint de delete 
    def test_delete_game_by_id_success(self, game_payload, client):
        # crear juego exclusivo para este test
        create_resp = client.post("/api/v1/games/", json=game_payload)
        game_id = create_resp.json()["id"]

        # eliminarlo segun el id
        delete_resp = client.delete(f"/api/v1/games/{game_id}")
        assert delete_resp.status_code == 204

        # verificar que ya no existe
        get_resp = client.get(f"/api/v1/games/{game_id}")
        assert get_resp.status_code == 404

    # prueba el endpoint de delete con un id inexistente
    def test_delete_game_by_id_not_found(self, client):
        response = client.delete("/api/v1/games/id-inexistente_jeje")
        assert response.status_code == 404

    # prueba el endpoint de delete 2 veces para ver si se elimino a la primera, si sale a la segunda tambien esta mal
    def test_delete_game_by_id_idempotent(self, game_payload, client):
        create_resp = client.post("/api/v1/games/", json=game_payload)
        game_id = create_resp.json()["id"]
        client.delete(f"/api/v1/games/{game_id}")
        second_delete = client.delete(f"/api/v1/games/{game_id}")
        assert second_delete.status_code == 404


class TestDeleteGameByTitle:
    # prueba el endpoint de delete by title
    def test_delete_game_by_title_success(self, game_payload, client):
        payload = {**game_payload, "title": "Juego con Titulo a Eliminar"}
        create_resp = client.post("/api/v1/games/", json=payload)
        game_title = create_resp.json()["title"]

        # eliminarlo segun el title
        delete_resp = client.delete(f"/api/v1/games/title/{game_title}")
        assert delete_resp.status_code == 204

        # verificar que ya no existe
        get_resp = client.get(f"/api/v1/games/title/{game_title}")
        assert get_resp.status_code == 404

    #  prueba el endpoint de delete con un title inexistente
    def test_delete_game_by_title_not_found(self, client):
        response = client.delete("/api/v1/games/title/TituloNoExiste")
        assert response.status_code == 404