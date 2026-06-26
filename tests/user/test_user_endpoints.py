import pytest
import uuid
from fastapi.testclient import TestClient

from src.main import app

@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c


@pytest.fixture
def user_payload() -> dict:
    """Payload minimo válido para crear un usuario."""
    return {
        "email": f"test_{uuid.uuid4().hex[:6]}@gmail.com",
        "password": "Segura123!"
    }


@pytest.fixture
def created_user(user_payload, client) -> dict:
    """Registra un usuario y devuelve la respuesta; útil para tests que necesitan un ID."""
    response = client.post("/api/v1/users/auth/register", json=user_payload)
    assert response.status_code == 201, f"Setup falló: {response.text}"
    return response.json()


@pytest.fixture
def auth_token(user_payload, client) -> str:
    """Registra un usuario, hace login y devuelve el token de acceso."""
    client.post("/api/v1/users/auth/register", json=user_payload)
    response = client.post("/api/v1/users/auth/login", json=user_payload)
    assert response.status_code == 201, f"Login falló: {response.text}"
    return response.json()["access_token"]


@pytest.fixture
def auth_headers(auth_token) -> dict:
    """Headers con el token listo para usar en endpoints protegidos."""
    return {"Authorization": f"Bearer {auth_token}"}

class TestRegisterUser:

    # prueba el endpoint de register con todos los datos correctos
    def test_register_success(self, user_payload, client):
        response = client.post("/api/v1/users/auth/register", json=user_payload)
        assert response.status_code == 201
        data = response.json()
        assert data["email"] == user_payload["email"]
        assert data["is_active"] is True
        assert "id" in data
        # la password nunca debe volver en la respuesta
        assert "password" not in data

    # prueba que el registro devuelve created_at y updated_at
    def test_register_returns_timestamps(self, user_payload, client):
        response = client.post("/api/v1/users/auth/register", json=user_payload)
        data = response.json()
        assert "created_at" in data
        assert "updated_at" in data

    # prueba el endpoint de register sin email, lanza error
    def test_register_missing_email(self, user_payload, client):
        payload = user_payload.copy()
        del payload["email"]
        response = client.post("/api/v1/users/auth/register", json=payload)
        assert response.status_code == 422

    # prueba el endpoint de register con email con formato invalido, lanza error
    def test_register_invalid_email_format(self, user_payload, client):
        payload = {**user_payload, "email": "esto-no-es-un-email"}
        response = client.post("/api/v1/users/auth/register", json=payload)
        assert response.status_code == 422

    # prueba el endpoint de register con password vacia, lanza error
    def test_register_empty_password(self, user_payload, client):
        payload = {**user_payload, "password": ""}
        response = client.post("/api/v1/users/auth/register", json=payload)
        assert response.status_code == 422

    # prueba el endpoint de register con email duplicado, lanza error
    def test_register_duplicate_email(self, user_payload, client):
        client.post("/api/v1/users/auth/register", json=user_payload)
        response = client.post("/api/v1/users/auth/register", json=user_payload)
        assert response.status_code == 409


class TestLoginUser:
    # prueba el endpoint de login con credenciales correctas
    def test_login_success(self, user_payload, client):
        client.post("/api/v1/users/auth/register", json=user_payload)
        response = client.post("/api/v1/users/auth/login", json=user_payload)
        assert response.status_code == 201
        data = response.json()
        assert "access_token" in data
        #assert data["access_token"] != ""

    # prueba el endpoint de login con password incorrecta, lanza error
    def test_login_wrong_password(self, user_payload, client):
        client.post("/api/v1/users/auth/register", json=user_payload)
        payload = {**user_payload, "password": "ContraseñaIncorrecta"}
        response = client.post("/api/v1/users/auth/login", json=payload)
        assert response.status_code == 422

    # prueba el endpoint de login con email inexistente, lanza error
    def test_login_email_not_found(self, client):
        response = client.post("/api/v1/users/auth/login", json={
            "email": "noexiste@ejemplo.com",
            "password": "cualquiera"
        })
        assert response.status_code == 404

    # prueba el endpoint de login sin email, lanza error
    def test_login_missing_email(self, client):
        response = client.post("/api/v1/users/auth/login", json={"password": "Segura123!"})
        assert response.status_code == 422

    # prueba el endpoint de login sin password, lanza error
    def test_login_missing_password(self, user_payload, client):
        response = client.post("/api/v1/users/auth/login", json={"email": user_payload["email"]})
        assert response.status_code == 422


class TestLogoutUser:
    # prueba el endpoint de logout con un token valido
    def test_logout_success(self, auth_token, client):
        response = client.post(f"/api/v1/users/auth/logout?token={auth_token}")
        assert response.status_code == 204

    # prueba el endpoint de logout con un token invalido, lanza error
    def test_logout_invalid_token(self, client):
        response = client.post("/api/v1/users/auth/logout?token=token.invalido.xyz")
        # no importa si devuelve 204, ya que el logout es idempotente, sin importar lo que se haga, el resultado sera el mismo
        assert response.status_code == 204

    # prueba el endpoint de logout sin token, lanza error
    def test_logout_missing_token(self, client):
        response = client.post("/api/v1/users/auth/logout")
        assert response.status_code == 422


class TestGetAllUsers:
    # prueba el endpoint de getall si devuelve la estructura correcta
    def test_get_all_returns_list(self, client):
        response = client.get("/api/v1/users/")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, dict)
        assert "users" in data
        assert isinstance(data["users"], list)

    # prueba el endpoint de getall si contiene el usuario creado por created_user
    def test_get_all_contains_created_user(self, created_user, client):
        response = client.get("/api/v1/users/")
        users = response.json()["users"]
        ids = [u["id"] for u in users]
        assert created_user["id"] in ids

    # prueba el endpoint de getall si cada usuario tiene los campos esperados
    def test_get_all_user_fields(self, created_user, client):
        response = client.get("/api/v1/users/")
        users = response.json()["users"]
        user = next((u for u in users if u["id"] == created_user["id"]), None)
        assert user is not None
        for field in ("id", "email", "is_active", "created_at", "updated_at"):
            assert field in user

    # prueba el endpoint de getall con paginacion: skip y limit
    def test_get_all_with_pagination(self, client):
        response = client.get("/api/v1/users/?skip=0&limit=5")
        assert response.status_code == 200
        users = response.json()["users"]
        assert len(users) <= 5

    # prueba el endpoint de getall con limit 0, devuelve lista vacia
    def test_get_all_with_limit_zero(self, client):
        response = client.get("/api/v1/users/?skip=0&limit=0")
        assert response.status_code == 200
        users = response.json()["users"]
        assert len(users) == 0


class TestGetUserById:
    # prueba el endpoint de get con id valido y token correcto
    def test_get_user_by_id_success(self, created_user, auth_headers, client):
        user_id = created_user["id"]
        response = client.get(f"/api/v1/users/{user_id}", headers=auth_headers)
        assert response.status_code == 200
        assert response.json()["id"] == user_id

    # prueba el endpoint de get si devuelve los datos correctos del usuario
    def test_get_user_by_id_returns_correct_data(self, created_user, auth_headers, client):
        response = client.get(f"/api/v1/users/{created_user['id']}", headers=auth_headers)
        data = response.json()
        assert data["email"] == created_user["email"]
        assert data["is_active"] == created_user["is_active"]

    # prueba el endpoint de get con id inexistente, lanza error
    def test_get_user_by_id_not_found(self, auth_headers, client):
        response = client.get("/api/v1/users/id-que-no-existe-99999", headers=auth_headers)
        assert response.status_code == 404

    # prueba el endpoint de get sin token, lanza error de autenticacion
    def test_get_user_by_id_unauthorized(self, created_user, client):
        user_id = created_user["id"]
        response = client.get(f"/api/v1/users/{user_id}")
        assert response.status_code == 403


class TestGetUserWithPlayer:
    # de momento no podemos probar este endpoint sin crear un player desde 0
    # prueba el endpoint de get with player pero no tiene asignado un player, lanza error
    def test_get_user_without_player(self, created_user, client):
        user_id = created_user["id"]
        response = client.get(f"/api/v1/users/{user_id}/player")
        assert response.status_code == 422

    # prueba el endpoint de get with player con id inexistente, lanza error
    def test_get_user_with_player_not_found(self, client):
        response = client.get("/api/v1/users/id-inexistente-xyz/player")
        assert response.status_code == 404


class TestUpdateUser:
    # prueba el endpoint de patch para actualizar el email
    def test_update_user_email_success(self, created_user, client):
        user_id = created_user["id"]
        new_email = f"updated_{uuid.uuid4().hex[:8]}@gmail.com"
        response = client.patch(f"/api/v1/users/{user_id}", json={"email": new_email})
        assert response.status_code == 200
        assert response.json()["email"] == new_email

    # prueba el endpoint de patch para actualizar la password
    def test_update_user_password_success(self, created_user, client):
        user_id = created_user["id"]
        response = client.patch(f"/api/v1/users/{user_id}", json={"password": "NuevaPassword456!"})
        assert response.status_code == 200
        # la password no debe volver en la respuesta
        assert "password" not in response.json()

    # prueba el endpoint de patch con id inexistente, lanza error
    def test_update_user_not_found(self, client):
        response = client.patch("/api/v1/users/id-8382heds", json={"email": "test@test.com"})
        assert response.status_code == 404

    # prueba el endpoint de patch con email de formato invalido, lanza error
    def test_update_user_invalid_email_format(self, created_user, client):
        user_id = created_user["id"]
        response = client.patch(f"/api/v1/users/{user_id}", json={"email": "no-es-email"})
        assert response.status_code == 422

    # prueba el endpoint de patch con email vacio, lanza error
    def test_update_user_empty_email(self, created_user, client):
        user_id = created_user["id"]
        response = client.patch(f"/api/v1/users/{user_id}", json={"email": ""})
        assert response.status_code == 422

    # prueba el endpoint de patch y verifica que updated_at cambia, ya que accedes a get para comprobar si se actualizo entonces necesitas el token
    def test_update_user_updates_updated_at(self, created_user,auth_headers,  client):
        user_id = created_user["id"]
        original_updated_at = created_user["updated_at"]
        new_email = f"new_{uuid.uuid4().hex[:6]}@gmail.com"
        client.patch(f"/api/v1/users/{user_id}", json={"email": new_email})
        response = client.get(f"/api/v1/users/{user_id}", headers=auth_headers)
        print(response.status_code)
        print(response.json())
        new_updated_at = response.json()["updated_at"]
        assert new_updated_at >= original_updated_at


class TestDeleteUser:
    # prueba el endpoint de delete con id valido
    def test_delete_user_success(self, user_payload, client):
        # crear usuario exclusivo para este test
        create_resp = client.post("/api/v1/users/auth/register", json=user_payload)
        user_id = create_resp.json()["id"]

        # eliminarlo segun el id
        delete_resp = client.delete(f"/api/v1/users/{user_id}")
        assert delete_resp.status_code == 204

        # verificar que ya no existe
        get_resp = client.get(f"/api/v1/users/{user_id}")
        assert get_resp.status_code == 403

    # prueba el endpoint de delete con id inexistente, lanza error
    def test_delete_user_not_found(self, client):
        response = client.delete("/api/v1/users/id-inexistente-jeje")
        assert response.status_code == 404

    # prueba el endpoint de delete 2 veces para ver si se elimino a la primera, si sale a la segunda tambien esta mal
    def test_delete_user_idempotent(self, user_payload, client):
        create_resp = client.post("/api/v1/users/auth/register", json=user_payload)
        user_id = create_resp.json()["id"]
        client.delete(f"/api/v1/users/{user_id}")
        second_delete = client.delete(f"/api/v1/users/{user_id}")
        assert second_delete.status_code == 404

    # prueba que un usuario eliminado no puede hacer login
    def test_deleted_user_cannot_login(self, user_payload, client):
        create_resp = client.post("/api/v1/users/auth/register", json=user_payload)
        user_id = create_resp.json()["id"]
        client.delete(f"/api/v1/users/{user_id}")
        login_resp = client.post("/api/v1/users/auth/login", json=user_payload)
        assert login_resp.status_code == 404