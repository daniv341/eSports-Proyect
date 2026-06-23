import pytest
from datetime import datetime, timezone

from src.user.domain.user import User
from src.user.domain.validate_user import Email, Password
from src.shared.exceptions.domain_exceptions import InvalidValueException


def make_user(**overrides) -> User:
    """Factory con valores válidos por defecto para tests."""
    defaults = dict(
        id="01JTES67371",
        email="prueba@gmail.com",
        password="Password123",
        created_at=datetime.now(timezone.utc),
        updated_at=datetime.now(timezone.utc),
    )
    defaults.update(overrides)
    return User(**defaults)


class TestCreateUser:
    def test_create_valid(self):
        user = make_user(email="danielvaca123@gmail.com")
        assert user.email == "danielvaca123@gmail.com"

class TestEmail:
    def test_invalid_email(self):
        with pytest.raises(InvalidValueException):
            Email("abc")

    def test_valid_email(self):
        email = Email("prueba@gmail.com")
        assert email.value == "prueba@gmail.com"

class TestPassword:
    def test_password_without_uppercase(self):
        with pytest.raises(InvalidValueException):
            Password("password123")

    def test_password_without_lowercase(self):
        with pytest.raises(InvalidValueException):
            Password("PASSWORD123")

    def test_password_without_number(self):
        with pytest.raises(InvalidValueException):
            Password("Password")

    def test_valid_password(self):
        password = Password("Password123")
        assert password.value == "Password123"


class TestUserBehaviors:
    def test_activate(self):
        user = make_user(is_active=False)
        assert user.is_active==False
