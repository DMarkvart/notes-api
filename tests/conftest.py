import pytest
from fastapi.testclient import TestClient
from main import app
from storage import json_storage

client = TestClient(app)

INITIAL_NOTES ={
    1: {
        "id": 1,
        "title": "Купить продукты",
        "content": "Молоко, хлеб, яйца",
        "tag": "personal"
    },
    2: {
        "id": 2,
        "title": "Созвон с командой",
        "content": "Обсудить sprint review",
        "tag": "work"
    },
    3: {
        "id": 3,
        "title": "Изучить SQLAlchemy",
        "content": "Прочитать документацию по ORM",
        "tag": "work"
    },
}

@pytest.fixture(autouse=True)
def reset_storage():
    json_storage.save(INITIAL_NOTES)
    yield
    json_storage.save({})
