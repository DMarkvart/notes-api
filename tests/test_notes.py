from conftest import client


def test_get_all_notes() -> None:
    response = client.get("/notes")
    assert response.status_code == 200
    assert len(response.json()) == 3


def test_get_note_by_id() -> None:
    response = client.get("/notes/1")
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Купить продукты"
    assert data["content"] == "Молоко, хлеб, яйца"
    assert data["tag"] == "personal"


def test_get_note_not_found() -> None:
    response = client.get("/notes/2222")
    assert response.status_code == 404


def test_get_notes_by_tag() -> None:
    response = client.get("/notes?tag=personal")
    assert response.status_code == 200
    assert len(response.json()) == 1

    response = client.get("/notes?tag=work")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_create_note() -> None:
    payload = {
        "title": "Созвон с родителями",
        "content": "Спросить как дела",
        "tag": "personal"
    }
    response = client.post("/notes", json=payload)
    assert response.status_code == 201

    data = response.json()
    assert data["title"] == payload["title"]
    assert data["content"] == payload["content"]
    assert data["tag"] == payload["tag"]


def test_create_note_invalid() -> None:
    payload = {
        "title": "",
        "content": "Спросить как дела",
        "tag": "personal"
    }
    response = client.post("/notes", json=payload)
    assert response.status_code == 422


def test_update_note() -> None:
    payload = {
        "title": "Созвон с родителями",
        "content": "Спросить как дела",
        "tag": "personal"
    }
    response = client.put("/notes/1", json=payload)
    assert response.status_code == 200

    data = response.json()
    assert data["title"] == payload["title"]
    assert data["content"] == payload["content"]
    assert data["tag"] == payload["tag"]


def test_delete_note() -> None:
    assert client.delete("/notes/1").status_code == 204
