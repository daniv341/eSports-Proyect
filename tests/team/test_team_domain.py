import pytest
from datetime import datetime, timezone

from src.team.domain.team import Team, TeamStatus
from src.team.domain.validate_team import Name
from src.shared.exceptions.domain_exceptions import InvalidValueException


def make_team(**overrides) -> Team:
    """Factory con valores válidos por defecto para tests."""
    defaults = dict(
        id="01JTEST00000000000000000001",
        name="Test Team",
        tag="HSG",
        country="KBSJSFKWKE",
        status=TeamStatus.ACTIVE,
        created_at=datetime.now(timezone.utc),
        updated_at=datetime.now(timezone.utc),
    )
    defaults.update(overrides)
    return Team(**defaults)


class TestCreateTeam:
    def test_create_valid(self):
        team = make_team()
        assert team.name == "Test Team"
        assert team.status == TeamStatus.ACTIVE

class TestName:
    def test_invalid_name(self):
        with pytest.raises(InvalidValueException):
            Name("ab")

    def test_valid_name(self):
        username = Name("equipito")
        assert username.value == "equipito"

class TestStatus:
    def test_ban_player(self):
        status = TeamStatus.BANNED
        assert status.value == TeamStatus.BANNED

    def test_active_player(self):
        status = TeamStatus.ACTIVE
        assert status.value == TeamStatus.ACTIVE

    def test_cannot_suspend_banned_player(self):
        player = make_team(status=TeamStatus.BANNED)
        with pytest.raises(InvalidValueException):
            player.banned_changed_to_suspended(TeamStatus.SUSPENDED)
        assert player.status == TeamStatus.BANNED
