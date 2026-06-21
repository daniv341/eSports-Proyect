import pytest
from datetime import datetime, timezone

from src.player.domain.player import Player, PlayerStatus, GamePlatform
from src.shared.exceptions.domain_exceptions import InvalidValueException


def make_player(**overrides) -> Player:
    defaults = dict(
        id="01J5T1234",
        username="ProGamer99",
        email="gamer@esports.com",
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
        assert player.total_wins == 0
        assert player.win_rate == 0.0

    def test_raises_if_username_too_short(self):
        with pytest.raises(InvalidValueException):
            make_player(username="ab")

    def test_raises_if_email_invalid(self):
        with pytest.raises(InvalidValueException):
            make_player(email="not-an-email")

    def test_raises_if_full_name_empty(self):
        with pytest.raises(InvalidValueException):
            make_player(full_name=" ")


class TestPlayerBehaviors:
    def test_win_increments_wins(self):
        player = make_player()
        player.win_match()
        assert player.total_wins == 1

    def test_lose_increments_losses(self):
        player = make_player()
        player.lose_match()
        assert player.total_losses == 1

    def test_win_rate_calculation(self):
        player = make_player()
        player.win_match()
        player.win_match()
        player.lose_match()
        assert player.win_rate == pytest.approx(66.67)

    def test_add_earnings(self):
        player = make_player()
        player.add_earnings(500.0)
        assert player.total_earnings == 500.0

    def test_add_negative_earnings_raises(self):
        player = make_player()
        with pytest.raises(InvalidValueException):
            player.add_earnings(-100.0)

    def test_suspend_active_player(self):
        player = make_player()
        player.suspend()
        assert player.status == PlayerStatus.SUSPENDED

    def test_ban_player(self):
        player = make_player()
        player.ban()
        assert player.status == PlayerStatus.BANNED

    def test_cannot_suspend_banned_player(self):
        player = make_player()
        player.ban()
        with pytest.raises(InvalidValueException):
            player.suspend()

    def test_activate_suspended_player(self):
        player = make_player()
        player.suspend()
        player.activate()
        assert player.status == PlayerStatus.ACTIVE
