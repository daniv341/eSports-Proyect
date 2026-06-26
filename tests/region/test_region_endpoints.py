import pytest
import uuid
import random
from fastapi.testclient import TestClient

from src.main import app

from src.region.domain.region import RegionType

#funcion que te entrega type aleatorios
def random_regiontype() -> str:
    return random.choice(list(RegionType)).value

@pytest.fixture 
def client(): 
    with TestClient(app) as c: 
        yield c

@pytest.fixture #datos reutilizables
def region_payload() -> dict:
    """Payload mínimo válido para crear una region."""
    return {
        "country": f"pais: {uuid.uuid4().hex[:10]}",
        "type": random_regiontype()
    }   

@pytest.fixture
def created_region(region_payload, client) -> dict:
    """Crea un region y devuelve la respuesta; útil para tests que necesitan un ID."""
    # si sale el blanco en el json, post, status_code, ETC no importa, nose porque lo hace jeje
    response = client.post("/api/v1/regions/", json=region_payload)
    assert response.status_code == 201, f"Setup falló: {response.text}"
    return response.json()

class TestCreateRegion:
    # prueba el endpoint de post con todos los atributos
    def test_create_region_success(self, region_payload, client):
        response = client.post("/api/v1/regions/", json=region_payload)
        assert response.status_code == 201
        data = response.json()
        assert data["country"] == region_payload["country"]
        assert data["type"] == region_payload["type"]
        assert data["status"] == "ACTIVE"
        assert "id" in data

    # prueba el endpoint de post sin el country, lanza error
    def test_create_region_missing_required_field(self, region_payload, client):
        payload = region_payload.copy()
        del payload["country"]
        response = client.post("/api/v1/regions/", json=payload)
        assert response.status_code == 422   # no se puede crear una region sin titulo

    # prueba el endpoint de post con type invalido, lanza error
    def test_create_region_invalid_type(self, region_payload, client):
        payload = {**region_payload, "type": "NOSE"}  # no existe en el enum
        response = client.post("/api/v1/regions/", json=payload)
        assert response.status_code == 422

    # prueba el endpoint de post con country vacio, lanza error
    def test_create_region_empty_country(self, region_payload, client):
        payload = {**region_payload, "country": ""}
        response = client.post("/api/v1/regions/", json=payload)
        assert response.status_code == 422

    # prueba el endpoint de post si devuelve created_at y updated_at
    def test_create_region_returns_timestamps(self, client):
        payload = {
            "country": "Argentina",
            "type": "SA",
        }
        response = client.post("/api/v1/regions/", json=payload)
        data = response.json()
        assert "created_at" in data
        assert "updated_at" in data


class TestGetAllRegions:
    # prueba el endpoint de getall si devuelve lo que tiene hasta ahora
    def test_get_all_returns_list(self, client):
        response = client.get("/api/v1/regions/")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, dict)
        assert "regions" in data
        assert isinstance(data["regions"], list)

    # prueba el endpoint de getall si contiene lo que fue creado por created_region
    def test_get_all_contains_created_region(self, created_region, client):
        response = client.get("/api/v1/regions/")
        regions = response.json()["regions"]
        ids = [r["id"] for r in regions]
        assert created_region["id"] in ids

    # prueba el endpoint de getall si devuelve todos los campos correspondientes del dto
    def test_get_all_region_fields(self, created_region, client):
        response = client.get("/api/v1/regions/")
        print(type(response.json()))
        print(response.json())
        regions = response.json()["regions"]
        region = next((r for r in regions if r["id"] == created_region["id"]), None)
        assert region is not None
        for field in ("id", "country", "type"):
            assert field in region


class TestGetRegionById:
    # prueba el endpoint de get si devuelve lo que fue creado por created_region con su respectivo id
    def test_get_region_by_id_success(self, created_region, client):
        region_id = created_region["id"]
        response = client.get(f"/api/v1/regions/{region_id}")
        assert response.status_code == 200
        assert response.json()["id"] == region_id

    # prueba el endpoint de get si falla al consultar un id que no existe
    def test_get_region_by_id_not_found(self, client):
        response = client.get("/api/v1/regions/id-que-no-existe-99999")
        assert response.status_code == 404

    # prueba el endpoint de get si contiene ciertos campos que fueron creados por created_region
    def test_get_region_by_id_returns_correct_data(self, created_region, client):
        response = client.get(f"/api/v1/regions/{created_region['id']}")
        data = response.json()
        assert data["country"] == created_region["country"]
        assert data["type"] == created_region["type"]


class TestUpdateRegion:
    # prueba el endpoint de patch para actualizar 1 atributo
    def test_update_region_by_id_success(self, created_region, client):
        region_id = created_region["id"]
        update_payload = {
            "status": "INACTIVE",
        }
        response = client.patch(f"/api/v1/regions/{region_id}", json=update_payload)
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "INACTIVE"

    # prueba el endpoint de patch para actualizar un region con id inexistente, lanza error
    def test_update_region_by_id_not_found(self, client):
        response = client.patch("/api/v1/regions/id-8382heds", json={"status": "INACTIVE"})
        assert response.status_code == 404

    # prueba el endpoint de patch para actualizar y ver si update_at es mayor
    def test_update_region_updates_updated_at(self, created_region, client):
        region_id = created_region["id"]
        original_updated_at = created_region["updated_at"]
        client.patch(f"/api/v1/regions/{region_id}", json={"status": "INACTIVE"})
        response = client.get(f"/api/v1/regions/{region_id}")
        new_updated_at = response.json()["updated_at"]
        # updated_at debe haber cambiado (o ser igual si es muy rápido — depende)
        assert new_updated_at >= original_updated_at

    # prueba el endpoint de patch al actualizar a un status que no existe
    def test_update_region_invalid_status(self, created_region, client):
        response = client.patch(f"/api/v1/regions/{created_region['id']}", json={"status": "INVALID"})
        assert response.status_code == 422


class TestDeleteRegion:
    # prueba el endpoint de delete 
    def test_delete_region_by_id_success(self, region_payload, client):
        # crear una region exclusiva para este test
        create_resp = client.post("/api/v1/regions/", json=region_payload)
        region_id = create_resp.json()["id"]

        # eliminarlo segun el id
        delete_resp = client.delete(f"/api/v1/regions/{region_id}")
        assert delete_resp.status_code == 204

        # verificar que ya no existe
        get_resp = client.get(f"/api/v1/regions/{region_id}")
        assert get_resp.status_code == 404

    # prueba el endpoint de delete con un id inexistente
    def test_delete_region_by_id_not_found(self, client):
        response = client.delete("/api/v1/regions/id-inexistente_jeje")
        assert response.status_code == 404

    # prueba el endpoint de delete 2 veces para ver si se elimino a la primera, si sale a la segunda tambien esta mal
    def test_delete_region_by_id_idempotent(self, region_payload, client):
        create_resp = client.post("/api/v1/regions/", json=region_payload)
        region_id = create_resp.json()["id"]
        client.delete(f"/api/v1/regions/{region_id}")
        second_delete = client.delete(f"/api/v1/regions/{region_id}")
        assert second_delete.status_code == 404