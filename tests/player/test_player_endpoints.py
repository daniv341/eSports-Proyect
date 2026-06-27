import pytest
import uuid
import random
from fastapi.testclient import TestClient

from src.main import app

PLATFORM_IDS = [
    "01KW27DNJ7RJAPNYWXZN9AD51P",
    "01KW27DNYHG9SYCMBTE1MV4DD0",
    "01KW27DPAR7DZHA137ZHMKAC9X"
]

REGION_IDS = [
    "01KW27EXTWSNWBF36PJAT8RTHS",
    "01KW27EXYXSR7MGKCPDMHPQJCV",
    "01KW27EY4QVNE2ABBF1SKAYD7X",
    "01KW27EYAH70CTJYD9RCHE2XXR",
    "01KW27EYGDXTAJJ05XPZF8Q3Y8"
]

GAME_IDS = [
    "01KW27VZS5GCB1DQPNYA99277C",
    "01KW27W00HQC62HNFVD55TB2HA",
    "01KW27W04V0CVK2F64W141ZTTF",
    "01KW27W0BB59PG8D2YS6CC8YDY",
    "01KW27W0N8C08EWYTVF9S8HFVX",
    "01KW27W0VK5602908SJW0XBF5R",
    "01KW27W18AGV4KSSESWKBM5PNE",
]

USER_IDS = [
    "01KW2N6K93TDM1YSFYTCAR4AWF",
    "01KW2N6KPMSH617SD8QM5RV2TM",
    "01KW2N6M9AEYRY478CQ9KY3NH1",
    "01KW2N6MPFCGFAZ7QCZ9847VNC",
    "01KW2N6NAV030JRJ997JWT4K85",
    "01KW2N6P1B7HZZBBF2YTAC8C5V",
    "01KW2N6PV3DG3JQ8HV4FJ8R3MW",
    "01KW2N6QD6BHQSV3T2A1ZXKK4E",
    "01KW2N6R2WJRMF4NPXNMWGZ2ZV",
    "01KW2N6RTRVM9ZJR6K02MP9XBX",
    "01KW2N6SYFACB9EH0FFSA9JGB0",
    "01KW2N6TPATQ8ST0451X8A36Z2",
    "01KW2N6V07G2FRW6DTN56GS2NR",
    "01KW2N6VFPK1WRWT9HXAM1DYR3",
    "01KW2N6VW77FAYQWAP0SXK7BA8",
    "01KW2N6WHY42XS05J5GW8SJ3YG",
    "01KW2N6WWFNE3NJT74WRT9B4D4",
    "01KW2N6X6EKR6BGH1N7K1H1AXY"
]
_available_user_ids = USER_IDS.copy()
random.shuffle(_available_user_ids)

def random_user_id() -> str:
    global _available_user_ids

    if not _available_user_ids:
        _available_user_ids = USER_IDS.copy()
        random.shuffle(_available_user_ids)

    return _available_user_ids.pop()

#funcion que te entrega id_platform aleatorios
def random_platform_id() -> str:
    return random.choice(PLATFORM_IDS)

def random_region_id() -> str:
    return random.choice(REGION_IDS)

def random_game_id() -> str:
    return random.choice(GAME_IDS)

@pytest.fixture 
def client(): 
    with TestClient(app) as c: 
        yield c

@pytest.fixture #datos reutilizables
def player_payload() -> dict:
    """Payload mínimo válido para crear un player."""
    return {
        "user_id": random_user_id(),
        "username": f"username: {uuid.uuid4().hex[:8]}",
        "full_name": "danielito jeje",
        "country": random_region_id(),
        "date_of_birth": "2023-05-12T00:00:00Z",
        "game": random_game_id(),
        "platform": random_platform_id(),
        "bio": "esta es mi bio",
        "avatar_url": "url muy copada",
    }

@pytest.fixture
def created_player(player_payload, client) -> dict:
    """Crea un player y devuelve la respuesta; útil para tests que necesitan un ID."""
    # si sale el blanco en el json, post, status_code, ETC no importa, nose porque lo hace jeje
    response = client.post("/api/v1/players/", json=player_payload)
    assert response.status_code == 201, f"Setup falló: {response.text}"
    return response.json()

class TestCreatePlayer:
    # prueba el endpoint de post con todos los atributos
    def test_create_player_success(self, player_payload, client):
        response = client.post("/api/v1/players/", json=player_payload)
        assert response.status_code == 201
        data = response.json()
        assert data["username"] == player_payload["username"]
        assert data["date_of_birth"] == player_payload["date_of_birth"]
        assert data["status"] == "ACTIVE"
        assert "id" in data

    # prueba el endpoint de post sin los atributos opcionales
    def test_create_player_without_optional_fields(self, client):
        payload = {
            "user_id": random_user_id(),
            "username": f"username: {uuid.uuid4().hex[:8]}",
            "full_name": "danielito jeje",
            "country": random_region_id(),
            "date_of_birth": "2023-05-12T00:00:00Z",
            "game": random_game_id(),
            "platform": random_platform_id(),
        }
        response = client.post("/api/v1/players/", json=payload)
        print(response.json())
        assert response.status_code == 201
        data = response.json()
        assert data["status"] == "ACTIVE"
        assert data["full_name"] == payload["full_name"]

    # prueba el endpoint de post sin el username, lanza error
    def test_create_player_missing_required_field(self, player_payload, client):
        payload = player_payload.copy()
        del payload["username"]
        response = client.post("/api/v1/players/", json=payload)
        assert response.status_code == 422   # Unprocessable Entity

    # prueba el endpoint de post con date_of_birth invalido, lanza error
    def test_create_player_invalid_date_format(self, player_payload, client):
        payload = {**player_payload, "date_of_birth": "no-es-una-fecha"}
        response = client.post("/api/v1/players/", json=payload)
        assert response.status_code == 422

    # prueba el endpoint de post con title vacio, lanza error
    def test_create_player_empty_title(self, player_payload, client):
        payload = {**player_payload, "username": ""}
        response = client.post("/api/v1/players/", json=payload)
        assert response.status_code == 422

    # prueba el endpoint de post si devuelve created_at y updated_at
    def test_create_player_returns_timestamps(self, client):
        payload = {
            "user_id": random_user_id(),
            "username": f"username: {uuid.uuid4().hex[:8]}",
            "full_name": "danielito jeje",
            "country": random_region_id(),
            "date_of_birth": "2023-05-12T00:00:00Z",
            "game": random_game_id(),
            "platform": random_platform_id(),
            "bio": "esta es mi bio",
            "avatar_url": "url muy copada",
        }
        response = client.post("/api/v1/players/", json=payload)
        data = response.json()
        assert "created_at" in data
        assert "updated_at" in data

class TestGetAllPlayers:
    # prueba el endpoint de getall si devuelve lo que tiene hasta ahora
    def test_get_all_returns_list(self, client):
        response = client.get("/api/v1/players/")
        print(response.json())
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, dict)
        assert "players" in data
        assert isinstance(data["players"], list)

    # prueba el endpoint de getall si contiene lo que fue creado por created_player
    def test_get_all_contains_created_player(self, created_player, client):
        response = client.get("/api/v1/players/")
        players = response.json()["players"]
        print(response.json())
        ids = [p["id"] for p in players]
        assert created_player["id"] in ids

    # prueba el endpoint de getall si devuelve todos los campos correspondientes del dto
    def test_get_all_player_fields(self, created_player, client):
        response = client.get("/api/v1/players/")
        players = response.json()["players"]
        print(response.json())
        player = next((p for p in players if p["id"] == created_player["id"]), None)
        assert player is not None
        for field in ("id", "user_id", "username", "full_name", "date_of_birth", "game", "bio"):
            assert field in player


class TestGetPlayerById:
    # prueba el endpoint de get si devuelve lo que fue creado por created_player con su respectivo id
    def test_get_player_by_id_success(self, created_player, client):
        player_id = created_player["id"]
        response = client.get(f"/api/v1/players/{player_id}")
        assert response.status_code == 200
        assert response.json()["id"] == player_id

    # prueba el endpoint de get si falla al consultar un id que no existe
    def test_get_player_by_id_not_found(self, client):
        response = client.get("/api/v1/players/id-que-no-existe-99999")
        assert response.status_code == 404

    # prueba el endpoint de get si contiene ciertos campos que fueron creados por created_player
    def test_get_player_by_id_returns_correct_data(self, created_player, client):
        response = client.get(f"/api/v1/players/{created_player['id']}")
        data = response.json()
        assert data["username"] == created_player["username"]
        assert data["full_name"] == created_player["full_name"]
        assert data["bio"] == created_player["bio"]


class TestUpdateGame:
    # prueba el endpoint de patch para actualizar 2 atributos
    def test_update_player_by_id_success(self, created_player, client):
        player_id = created_player["id"]
        update_payload = {
            "status": "INACTIVE", 
            "bio": "biografia actualizada"
        }
        response = client.patch(f"/api/v1/players/{player_id}", json=update_payload)
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "INACTIVE"
        assert data["bio"] == "biografia actualizada"

    # prueba el endpoint de patch para actualizar un player con id inexistente, lanza error
    def test_update_player_by_id_not_found(self, client):
        response = client.patch("/api/v1/players/id-8382heds", json={"status": "INACTIVE"})
        assert response.status_code == 404

    # prueba el endpoint de patch para actualizar el status BANNED a SUSPENDED, lanza error
    def test_update_player_discontinued_to_inactive_raises_error(self, created_player, client):
        player_id = created_player["id"]
        # primero pasar a DISCONTINUED
        client.patch(f"/api/v1/players/{player_id}", json={"status": "BANNED"})
        # luego intentar pasar a INACTIVE
        response = client.patch(f"/api/v1/players/{player_id}", json={"status": "SUSPENDED"})
        assert response.status_code == 422

    # prueba el endpoint de patch para actualizar y ver si update_at es mayor
    def test_update_player_updates_updated_at(self, created_player, client):
        player_id = created_player["id"]
        original_updated_at = created_player["updated_at"]
        client.patch(f"/api/v1/players/{player_id}", json={"description": "Nueva descripcion"})
        response = client.get(f"/api/v1/players/{player_id}")
        new_updated_at = response.json()["updated_at"]
        # updated_at debe haber cambiado (o ser igual si es muy rápido — depende)
        assert new_updated_at >= original_updated_at

    # prueba el endpoint de patch al actualizar a un status que no existe
    def test_update_player_invalid_status(self, created_player, client):
        response = client.patch(f"/api/v1/players/{created_player['id']}", json={"status": "INVALID"})
        assert response.status_code == 422


class TestDeleteGame:
    # prueba el endpoint de delete 
    def test_delete_player_by_id_success(self, player_payload, client):
        # crear player exclusivo para este test
        create_resp = client.post("/api/v1/players/", json=player_payload)
        player_id = create_resp.json()["id"]

        # eliminarlo segun el id
        delete_resp = client.delete(f"/api/v1/players/{player_id}")
        assert delete_resp.status_code == 204

        # verificar que ya no existe
        get_resp = client.get(f"/api/v1/players/{player_id}")
        assert get_resp.status_code == 404

    # prueba el endpoint de delete con un id inexistente
    def test_delete_player_by_id_not_found(self, client):
        response = client.delete("/api/v1/players/id-inexistente-jeje")
        assert response.status_code == 404

    # prueba el endpoint de delete 2 veces para ver si se elimino a la primera, si sale a la segunda tambien esta mal
    def test_delete_player_by_id_idempotent(self, player_payload, client):
        create_resp = client.post("/api/v1/players/", json=player_payload)
        player_id = create_resp.json()["id"]
        client.delete(f"/api/v1/players/{player_id}")
        second_delete = client.delete(f"/api/v1/players/{player_id}")
        assert second_delete.status_code == 404