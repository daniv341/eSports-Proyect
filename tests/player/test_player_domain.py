import pytest
from datetime import datetime, timezone

from src.player.domain.player import Player, PlayerStatus, GamePlatform
from src.player.domain.validate_player import UserID, Username, FullName, MainGame
from src.shared.exceptions.domain_exceptions import InvalidValueException


def make_player(**overrides) -> Player:
    defaults = dict(
        id="01J5T1234",
        user_id="1234FDHAE",
        username="ProGamer99",
        full_name="Juan Pérez",
        country="Argentina",
        date_of_birth=datetime(2000, 5, 15, tzinfo=timezone.utc),
        main_game="League of Legends",
        platform=GamePlatform.PC,
    )
    defaults.update(overrides)
    return Player(**defaults)


class TestPlayerCreation:
    def test_creates_player_with_valid_data(self):
        player = make_player()
        assert player.username == "ProGamer99"
        assert player.status == PlayerStatus.ACTIVE

class TestUserID:
    def test_invalid_user_id(self):
        with pytest.raises(InvalidValueException):
            UserID("")

    def test_valid_user_id(self):
        user_id = Username("JJSDNENN1232")
        assert user_id.value == "JJSDNENN1232"

class TestUsername:
    def test_invalid_username(self):
        with pytest.raises(InvalidValueException):
            Username("ab")

    def test_valid_email(self):
        username = Username("Toad18")
        assert username.value == "Toad18"

class TestFullname:
    def test_invalid_username(self):
        with pytest.raises(InvalidValueException):
            FullName("a")

    def test_valid_email(self):
        username = Username("carlos perez")
        assert username.value == "carlos perez"

class TestMainGame:
    def test_main_game(self):
        with pytest.raises(InvalidValueException):
            MainGame("")

class TestStatus:
    def test_ban_player(self):
        status = PlayerStatus.BANNED
        assert status.value == PlayerStatus.BANNED

    def test_active_player(self):
        status = PlayerStatus.ACTIVE
        assert status.value == PlayerStatus.ACTIVE

    def test_cannot_suspend_banned_player(self):
        player = make_player(status=PlayerStatus.BANNED)
        with pytest.raises(InvalidValueException):
            player.banned_changed_to_suspended(PlayerStatus.SUSPENDED)
        assert player.status == PlayerStatus.BANNED