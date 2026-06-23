import pytest
from datetime import datetime, timezone

from src.game.domain.game import Game, GameStatus, Platform, Genres
from src.game.domain.validate_game import Title, Publisher
from src.shared.exceptions.domain_exceptions import InvalidValueException

# define una función para crear un juego con datos por defecto, pero que permita sobrescribir esos datos para probar diferentes casos
def make_game(**overrides) -> Game:
    defaults = dict(
        id="01J5T1234",
        title="Jueguito Bonito",
        genre=Genres.SPORTS,
        release_date=datetime(2020, 1, 1, tzinfo=timezone.utc),
        publisher="Game Studio",
        platform=Platform.PC,
        developer="Dev Team",
    )
    defaults.update(overrides)
    return Game(**defaults)

class TestGameCreation:
    # prueba que se puede crear un juego con datos validos
    def test_creates_game_with_valid_data(self):
        game = make_game()
        assert game.title == "Jueguito Bonito"
        assert game.status == GameStatus.ACTIVE

    # prueba que se lanza una excepción si el título es demasiado corto
    # prueba que se lanza una excepción si el editor es demasiado corto
class TestTitle:
    def test_invalid_title(self):
        with pytest.raises(InvalidValueException):
            Title("a")

    def test_valid_title(self):
        title = Title("Call of Duty")
        assert title.value == "Call of Duty"

class TestPublisher:
    def test_invalid_publisher(self):
        with pytest.raises(InvalidValueException):
            Title("a")

    def test_valid_publisher(self):
        publisher = Publisher("Activision")
        assert publisher.value == "Activision"

class TestStatus:
    def test_discontinued_game(self):
        status = GameStatus.DISCONTINUED
        assert status.value == GameStatus.DISCONTINUED

    def test_active_game(self):
        status = GameStatus.ACTIVE
        assert status.value == GameStatus.ACTIVE

    def test_cannot_discontinued_inactive_game(self):
        player = make_game(status=GameStatus.DISCONTINUED)
        with pytest.raises(InvalidValueException):
            player.discontinued_changed_to_inactive(GameStatus.INACTIVE)
        assert player.status == GameStatus.DISCONTINUED