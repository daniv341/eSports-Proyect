import pytest
from datetime import datetime, timezone

from src.user.domain.user import User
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

    def test_password_without_uppercase(self):
        with pytest.raises(InvalidValueException):
            make_user(password="password123")

    def test_password_without_lowercase(self):
        with pytest.raises(InvalidValueException):
            make_user(password="PASSWORD123")

    def test_password_without_number(self):
        with pytest.raises(InvalidValueException):
            make_user(password="Password")


class TestUserBehaviors:
    def test_activate(self):
        user = make_user(is_active=False)
        assert user.is_active==False

    def test_touch_updates_updated_at(self):
        user = make_user()
        before = user.updated_at
        user._touch()
        assert user.updated_at >= before
