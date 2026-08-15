import uuid
import pytest
import random
from fastapi.testclient import TestClient

from src.main import app

TEAM_IDS = [
"01KXY292YQ531JPP393RQXF5BC",
"01KXY29323DP940PCSJAY63FDV",
"01KXY2938YJ28CKWJX4V11VK61",
"01KXY298V57XRPCVWQBDXWJPBK",
"01KXY298Y95KYP2CGH4Z1V6BMZ",
"01KXY299565GZX9PVBTFX091HM"
]

PLAYER_IDS = [
"01KXY271A24KSH4X17JYYDR8F3",
"01KXY271E7PZS6NAF26JQN2WX0",
"01KXY271JVTQJKSY6CWNANFB9X",
"01KXY274QD61K5BXJ5SW8K98E5",
"01KXY274VWKG7TRCVN4BXJVERV",
"01KXY27507P75YRVXF2T0FD5R7",
"01KXY27A5856TSJE6R5G0WPEM9",
"01KXY27AA5S673G2EQTAQN067V"
]

def random_teams_id() -> str:
    return random.choice(TEAM_IDS)

def random_players_id() -> str:
    return random.choice(PLAYER_IDS)


@pytest.fixture 
def client(): 
    with TestClient(app) as c: 
        yield c


@pytest.fixture
def team_roster_payload() -> dict:
    """Payload mínimo válido para crear un team_roster."""
    captain = random_players_id()

    return {
        "team": random_teams_id(),
        "captain": captain,
        "players": [
            captain,
            random_players_id()
        ]
    }


@pytest.fixture
def created_team_roster(team_roster_payload, client) -> dict:
    """Crea un team_roster y devuelve la respuesta; útil para tests que necesitan un ID."""
    response = client.post("/api/v1/team_rosters/", json=team_roster_payload)
    assert response.status_code == 201, f"Setup falló: {response.text}"
    return response.json()


class TestCreateTeamRoster:
    # prueba el endpoint de post con todos los atributos
    def test_create_team_roster_success(self, team_roster_payload, client):
        response = client.post("/api/v1/team_rosters/", json=team_roster_payload)
        assert response.status_code == 201
        data = response.json()
        assert data["team"]["name"] != ""
        assert "id" in data

    # prueba el endpoint de post sin los atributos opcionales
    def test_create_team_roster_without_optional_fields(self, client):
        payload = {
            "team": random_teams_id(),
            "players": [
                random_players_id(),
                random_players_id()
            ]
        }
        response = client.post("/api/v1/team_rosters/", json=payload)
        print(response.json())
        assert response.status_code == 201
        data = response.json()
        assert data["team"]["name"] != ""

    # prueba el endpoint de post sin el name, lanza error
    def test_create_team_roster_missing_required_field(self, team_roster_payload, client):
        payload = team_roster_payload.copy()
        del payload["team"]
        response = client.post("/api/v1/team_rosters/", json=payload)
        assert response.status_code == 422   # Unprocessable Entity

    # prueba el endpoint de post con team vacio, lanza error
    def test_create_team_roster_empty_title(self, team_roster_payload, client):
        payload = {**team_roster_payload, "team": ""}
        response = client.post("/api/v1/team_rosters/", json=payload)
        assert response.status_code == 422

    # prueba el endpoint de post si devuelve created_at y updated_at
    def test_create_team_roster_returns_timestamps(self, client):
        captain = random_players_id()
        
        payload = {
            "team": random_teams_id(),
            "captain": captain,
            "players": [
                captain,
                random_players_id()
            ]
        }
        response = client.post("/api/v1/team_rosters/", json=payload)
        data = response.json()
        assert "created_at" in data
        assert "updated_at" in data


class TestGetAllTeamRosters:
    # prueba el endpoint de getall si devuelve lo que tiene hasta ahora
    def test_get_all_returns_list(self, client):
        response = client.get("/api/v1/team_rosters/")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, dict)
        assert "team_rosters" in data
        assert isinstance(data["team_rosters"], list)

    # prueba el endpoint de getall si contiene lo que fue creado por created_team_roster
    def test_get_all_contains_created_team_roster(self, created_team_roster, client):
        response = client.get("/api/v1/team_rosters/")
        team_rosters = response.json()["team_rosters"]
        ids = [p["id"] for p in team_rosters]
        assert created_team_roster["id"] in ids

    # prueba el endpoint de getall si devuelve todos los campos correspondientes del dto
    def test_get_all_team_roster_fields(self, created_team_roster, client):
        response = client.get("/api/v1/team_rosters/")
        team_rosters = response.json()["team_rosters"]
        print(response.json())
        team_roster = next((p for p in team_rosters if p["id"] == created_team_roster["id"]), None)
        assert team_roster is not None
        for field in ("team", "captain"):
            assert field in team_roster


class TestGetTeamRosterById:
    # prueba el endpoint de get si devuelve lo que fue creado por created_team_roster con su respectivo id
    def test_get_team_roster_by_id_success(self, created_team_roster, client):
        team_roster_id = created_team_roster["id"]
        response = client.get(f"/api/v1/team_rosters/{team_roster_id}")
        assert response.status_code == 200
        assert response.json()["id"] == team_roster_id

    # prueba el endpoint de get si falla al consultar un id que no existe
    def test_get_team_roster_by_id_not_found(self, client):
        response = client.get("/api/v1/team_rosters/id-que-no-existe-99999")
        assert response.status_code == 404

    # prueba el endpoint de get si contiene ciertos campos que fueron creados por created_team_roster
    def test_get_team_roster_by_id_returns_correct_data(self, created_team_roster, client):
        response = client.get(f"/api/v1/team_rosters/{created_team_roster['id']}")
        data = response.json()
        assert data["captain"] == created_team_roster["captain"]


class TestDeleteTeamRoster:
    # prueba el endpoint de delete 
    def test_delete_team_roster_by_id_success(self, team_roster_payload, client):
        # crear team_roster exclusivo para este test
        create_resp = client.post("/api/v1/team_rosters/", json=team_roster_payload)
        team_roster_id = create_resp.json()["id"]

        # eliminarlo segun el id
        delete_resp = client.delete(f"/api/v1/team_rosters/{team_roster_id}")
        assert delete_resp.status_code == 204

        # verificar que ya no existe
        get_resp = client.get(f"/api/v1/team_rosters/{team_roster_id}")
        assert get_resp.status_code == 404

    # prueba el endpoint de delete con un id inexistente
    def test_delete_team_roster_by_id_not_found(self, client):
        response = client.delete("/api/v1/team_rosters/id-inexistente-jeje")
        assert response.status_code == 404

    # prueba el endpoint de delete 2 veces para ver si se elimino a la primera, si sale a la segunda tambien esta mal
    def test_delete_team_roster_by_id_idempotent(self, team_roster_payload, client):
        create_resp = client.post("/api/v1/team_rosters/", json=team_roster_payload)
        team_roster_id = create_resp.json()["id"]
        client.delete(f"/api/v1/team_rosters/{team_roster_id}")
        second_delete = client.delete(f"/api/v1/team_rosters/{team_roster_id}")
        assert second_delete.status_code == 404
