import pytest
from datetime import datetime, timezone

from src.game.domain.game import Game, GameStatus, Platform, Genres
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
    def test_raises_if_title_too_short(self):
        with pytest.raises(InvalidValueException):
            make_game(title="a")

    # prueba que se lanza una excepción si el editor es demasiado corto
    def test_raises_if_publisher_too_short(self):
        with pytest.raises(InvalidValueException):
            make_game(publisher="a")

class TestGameBehaviors:
    # prueba que el método inactive cambia el estado del juego a INACTIVE
    def test_inactive_changes_status(self):
        game = make_game()
        game.inactive()
        assert game.status == GameStatus.INACTIVE

    # prueba que el método discontinue cambia el estado del juego a DISCONTINUED
    def test_discontinue_changes_status(self):
        game = make_game()
        game.discontinued()
        assert game.status == GameStatus.DISCONTINUED