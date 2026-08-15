import pytest
from datetime import datetime, timezone

from src.team_roster.domain.team_roster import TeamRoster
from src.shared.exceptions.domain_exceptions import InvalidValueException


def make_team_roster(**overrides) -> TeamRoster:
    """Factory con valores válidos por defecto para tests."""
    defaults = dict(
        team="01JTEST00000000000000000001",
        captain="Test TeamRoster",
        players= ""
    )
    defaults.update(overrides)
    return TeamRoster(**defaults)


class TestCreateTeamRoster:
    def test_create_valid(self):
        team_roster = make_team_roster()
