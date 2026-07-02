import pytest
from datetime import datetime, timezone

from src.tournament.domain.tournament import Tournament, TournamentStatus
from src.tournament.domain.validate_tournament import Name, Organizer, PrizePool
from src.shared.exceptions.domain_exceptions import InvalidValueException


def make_tournament(**overrides) -> Tournament:
    """Factory con valores válidos por defecto para tests."""
    defaults = dict(
        id="01JTEST000000000001",
        name="Test Tournament",
        game="HHEWKDNSKHENDSKMX",
        status=TournamentStatus.UPCOMING,
        description="esta es una desription",
        organizer="micael",
        start_date=datetime(2000, 5, 15, tzinfo=timezone.utc),
        end_date=datetime(2000, 7, 15, tzinfo=timezone.utc),
        prize_pool=100000,
        created_at=datetime.now(timezone.utc),
        updated_at=datetime.now(timezone.utc),
    )
    defaults.update(overrides)
    return Tournament(**defaults)


class TestTournamentCreation:
    def test_creates_tournament_with_valid_data(self):
        tournament = make_tournament()
        assert tournament.name == "Test Tournament"
        assert tournament.status == TournamentStatus.UPCOMING

    def test_name_too_short_raises(self):
        with pytest.raises(InvalidValueException):
            make_tournament(name="A")

class TestName:
    def test_invalid_name(self):
        with pytest.raises(InvalidValueException):
            Name("ab")

    def test_valid_name(self):
        name = Name("torneito")
        assert name.value == "torneito"

class TestOrganizer:
    def test_invalid_organizer(self):
        with pytest.raises(InvalidValueException):
            Organizer("ab")

    def test_valid_organizer(self):
        organizer = Organizer("rodrigito")
        assert organizer.value == "rodrigito"

class TestPrizePool:
    def test_invalid_prize_pool(self):
        with pytest.raises(InvalidValueException):
            PrizePool(-123)

    def test_valid_prize_pool(self):
        prizepool = PrizePool(1000)
        assert prizepool.value == 1000

class TestStatus:
    def test_upcoming_tournament(self):
        status = TournamentStatus.UPCOMING
        assert status.value == TournamentStatus.UPCOMING

    def test_cannot_change_upcoming_to_completed(self):
        tournament = make_tournament(status=TournamentStatus.UPCOMING)
        with pytest.raises(InvalidValueException):
            tournament.change_status_tournament(TournamentStatus.COMPLETED)
        assert tournament.status == TournamentStatus.UPCOMING

    def test_cannot_change_suspended_to_completed(self):
        tournament = make_tournament(status=TournamentStatus.SUSPENDED)
        with pytest.raises(InvalidValueException):
            tournament.change_status_tournament(TournamentStatus.COMPLETED)
        assert tournament.status == TournamentStatus.SUSPENDED

    def test_cannot_change_ongoing_to_upcoming(self):
        tournament = make_tournament(status=TournamentStatus.ONGOING)
        with pytest.raises(InvalidValueException):
            tournament.change_status_tournament(TournamentStatus.UPCOMING)
        assert tournament.status == TournamentStatus.ONGOING

    def test_can_change_completed_to_upcoming(self):
        tournament = make_tournament(status=TournamentStatus.COMPLETED)
        tournament.change_status_tournament(TournamentStatus.UPCOMING)
        assert tournament.status == TournamentStatus.UPCOMING

    def test_cannot_change_completed_to_suspended(self):
        tournament = make_tournament(status=TournamentStatus.COMPLETED)
        with pytest.raises(InvalidValueException):
            tournament.change_status_tournament(TournamentStatus.SUSPENDED)
        assert tournament.status == TournamentStatus.COMPLETED

    def test_can_change_cancelled_to_upcoming(self):
        tournament = make_tournament(status=TournamentStatus.CANCELLED)
        tournament.change_status_tournament(TournamentStatus.UPCOMING)
        assert tournament.status == TournamentStatus.UPCOMING

    def test_cannot_change_cancelled_to_completed(self):
        tournament = make_tournament(status=TournamentStatus.CANCELLED)
        with pytest.raises(InvalidValueException):
            tournament.change_status_tournament(TournamentStatus.COMPLETED)
        assert tournament.status == TournamentStatus.CANCELLED
