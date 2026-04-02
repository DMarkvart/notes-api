from storage.json_storage import load, save


def create_note(data: dict) -> dict:
    notes = load()
    note_id = max(notes.keys(), default=0) + 1
    note = {"id": note_id, **data}

    notes[note_id] = note

    save(notes)
    return note


def get_all_notes(tag: str | None = None) -> list[dict]:
    notes = list(load().values())
    if tag is not None:
        notes = [n for n in notes if n.get('tag') == tag]
    return notes


def get_note_by_id(note_id: int) -> dict | None:
    notes = load()

    if note_id not in notes:
        return None
    return notes[note_id]


def update_note(note_id: int, data: dict) -> dict | None:
    notes = load()
    if note_id not in notes:
        return None
    notes[note_id] = {"id": note_id, **data}
    save(notes)

    return notes.get(note_id)


def delete_note(note_id: int) -> bool:
    notes = load()
    if note_id not in notes:
        return False
    del notes[note_id]
    save(notes)

    return True
