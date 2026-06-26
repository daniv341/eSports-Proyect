import pytest
import uuid
import random
from fastapi.testclient import TestClient

from src.main import app

PLATFORM_IDS = [
    "01KW27DNJ7RJAPNYWXZN9AD51P",
    "01KW27DNYHG9SYCMBTE1MV4DD0",
    "01KW27DPAR7DZHA137ZHMKAC9X"
]

REGION_IDS = [
    "01KW27EXTWSNWBF36PJAT8RTHS",
    "01KW27EXYXSR7MGKCPDMHPQJCV",
    "01KW27EY4QVNE2ABBF1SKAYD7X",
    "01KW27EYAH70CTJYD9RCHE2XXR",
    "01KW27EYGDXTAJJ05XPZF8Q3Y8"
]

GAME_IDS = [
    "01KW27VZS5GCB1DQPNYA99277C"
    "01KW27W00HQC62HNFVD55TB2HA"
    "01KW27W04V0CVK2F64W141ZTTF"
    "01KW27W0BB59PG8D2YS6CC8YDY"
    "01KW27W0N8C08EWYTVF9S8HFVX"
    "01KW27W0VK5602908SJW0XBF5R"
    "01KW27W18AGV4KSSESWKBM5PNE"
]

#funcion que te entrega id_platform aleatorios
def random_platform_id() -> str:
    return random.choice(PLATFORM_IDS)

def random_game_id() -> str:
    return random.choice(REGION_IDS)

def random_game_id() -> str:
    return random.choice(GAME_IDS)

@pytest.fixture 
def client(): 
    with TestClient(app) as c: 
        yield c

@pytest.fixture #datos reutilizables
def game_payload() -> dict:
    """Payload mínimo válido para crear un juego."""
    return {
        "title": f"jueguito: {uuid.uuid4().hex[:10]}",
        "genre": random_game_id(),
        "platform": random_platform_id(),
        "release_date": "2023-05-12T00:00:00Z",
        "publisher": "Nintendo",
        "developer": "Nintendo EPD",
        "description": "An epic adventure game."
    }