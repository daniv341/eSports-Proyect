import pytest
import uuid
import random
from fastapi.testclient import TestClient

from src.main import app

from src.platform.domain.platform import Console

#funcion que te entrega console aleatorios
def random_console() -> str:
    return random.choice(list(Console)).value

@pytest.fixture 
def client(): 
    with TestClient(app) as c: 
        yield c

@pytest.fixture #datos reutilizables
def platform_payload() -> dict:
    """Payload mínimo válido para crear un platform."""
    return {
        "console": random_console(),
        "status": "ACTIVE"
    }   

@pytest.fixture
def created_platform(platform_payload, client) -> dict:
    """Crea un platform y devuelve la respuesta; útil para tests que necesitan un ID."""
    # si sale el blanco en el json, post, status_code, ETC no importa, nose porque lo hace jeje
    response = client.post("/api/v1/platforms/", json=platform_payload)
    assert response.status_code == 201, f"Setup falló: {response.text}"
    return response.json()

class TestCreatePlatform:
    # prueba el endpoint de post con todos los atributos
    def test_create_platform_success(self, platform_payload, client):
        response = client.post("/api/v1/platforms/", json=platform_payload)
        assert response.status_code == 201
        data = response.json()
        assert data["console"] == platform_payload["console"]
        assert data["status"] == "ACTIVE"
        assert "id" in data

    # prueba el endpoint de post sin el console, lanza error
    def test_create_platform_missing_required_field(self, platform_payload, client):
        payload = platform_payload.copy()
        del payload["console"]
        response = client.post("/api/v1/platforms/", json=payload)
        assert response.status_code == 422   # no se puede crear una platform sin console

    # prueba el endpoint de post con status invalido, lanza error
    def test_create_platform_invalid_type(self, platform_payload, client):
        payload = {**platform_payload, "status": "NOSE"}  # no existe en el enum
        response = client.post("/api/v1/platforms/", json=payload)
        assert response.status_code == 422

    # prueba el endpoint de post con console vacio, lanza error
    def test_create_platform_empty_country(self, platform_payload, client):
        payload = {**platform_payload, "console": ""}
        response = client.post("/api/v1/platforms/", json=payload)
        assert response.status_code == 422


class TestGetAllPlatforms:
    # prueba el endpoint de getall si devuelve lo que tiene hasta ahora
    def test_get_all_returns_list(self, client):
        response = client.get("/api/v1/platforms/")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, dict)
        assert "platforms" in data
        assert isinstance(data["platforms"], list)

    # prueba el endpoint de getall si contiene lo que fue creado por created_platform
    def test_get_all_contains_created_platform(self, created_platform, client):
        response = client.get("/api/v1/platforms/")
        platforms = response.json()["platforms"]
        ids = [r["id"] for r in platforms]
        assert created_platform["id"] in ids

    # prueba el endpoint de getall si devuelve todos los campos correspondientes del dto
    def test_get_all_platform_fields(self, created_platform, client):
        response = client.get("/api/v1/platforms/")
        print(type(response.json()))
        print(response.json())
        platforms = response.json()["platforms"]
        platform = next((r for r in platforms if r["id"] == created_platform["id"]), None)
        assert platform is not None
        for field in ("id", "console", "status"):
            assert field in platform


class TestGetPlatformById:
    # prueba el endpoint de get si devuelve lo que fue creado por created_platform con su respectivo id
    def test_get_platform_by_id_success(self, created_platform, client):
        platform_id = created_platform["id"]
        response = client.get(f"/api/v1/platforms/{platform_id}")
        assert response.status_code == 200
        assert response.json()["id"] == platform_id

    # prueba el endpoint de get si falla al consultar un id que no existe
    def test_get_platform_by_id_not_found(self, client):
        response = client.get("/api/v1/platforms/id-que-no-existe-99999")
        assert response.status_code == 404

    # prueba el endpoint de get si contiene ciertos campos que fueron creados por created_platform
    def test_get_platform_by_id_returns_correct_data(self, created_platform, client):
        response = client.get(f"/api/v1/platforms/{created_platform['id']}")
        data = response.json()
        assert data["console"] == created_platform["console"]
        assert data["status"] == created_platform["status"]


class TestUpdatePlatform:
    # prueba el endpoint de patch para actualizar 1 atributo
    def test_update_platform_by_id_success(self, created_platform, client):
        platform_id = created_platform["id"]
        update_payload = {
            "status": "INACTIVE",
        }
        response = client.patch(f"/api/v1/platforms/{platform_id}", json=update_payload)
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "INACTIVE"

    # prueba el endpoint de patch para actualizar un platform con id inexistente, lanza error
    def test_update_platform_by_id_not_found(self, client):
        response = client.patch("/api/v1/platforms/id-8382heds", json={"status": "INACTIVE"})
        assert response.status_code == 404

    # prueba el endpoint de patch para actualizar y ver si update_at es mayor
    def test_update_platform_updates_updated_at(self, created_platform, client):
        platform_id = created_platform["id"]
        original_updated_at = created_platform["updated_at"]
        client.patch(f"/api/v1/platforms/{platform_id}", json={"status": "INACTIVE"})
        response = client.get(f"/api/v1/platforms/{platform_id}")
        new_updated_at = response.json()["updated_at"]
        # updated_at debe haber cambiado (o ser igual si es muy rápido — depende)
        assert new_updated_at >= original_updated_at

    # prueba el endpoint de patch al actualizar a un status que no existe
    def test_update_platform_invalid_status(self, created_platform, client):
        response = client.patch(f"/api/v1/platforms/{created_platform['id']}", json={"status": "INVALID"})
        assert response.status_code == 422


class TestDeletePlatform:
    # prueba el endpoint de delete 
    def test_delete_platform_by_id_success(self, platform_payload, client):
        # crear una platform exclusiva para este test
        create_resp = client.post("/api/v1/platforms/", json=platform_payload)
        platform_id = create_resp.json()["id"]

        # eliminarlo segun el id
        delete_resp = client.delete(f"/api/v1/platforms/{platform_id}")
        assert delete_resp.status_code == 204

        # verificar que ya no existe
        get_resp = client.get(f"/api/v1/platforms/{platform_id}")
        assert get_resp.status_code == 404

    # prueba el endpoint de delete con un id inexistente
    def test_delete_platform_by_id_not_found(self, client):
        response = client.delete("/api/v1/platforms/id-inexistente_jeje")
        assert response.status_code == 404

    # prueba el endpoint de delete 2 veces para ver si se elimino a la primera, si sale a la segunda tambien esta mal
    def test_delete_platform_by_id_idempotent(self, platform_payload, client):
        create_resp = client.post("/api/v1/platforms/", json=platform_payload)
        platform_id = create_resp.json()["id"]
        client.delete(f"/api/v1/platforms/{platform_id}")
        second_delete = client.delete(f"/api/v1/platforms/{platform_id}")
        assert second_delete.status_code == 404