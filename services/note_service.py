from storage.json_storage import load, save


def create_note(data: dict) -> dict:
    notes = load()
    note_id = max(notes.keys(), default=0) + 1
    note = {"id": note_id, **data}

    notes[note_id] = note

    save(notes)
    return note


def get_all_notes(tag: str | None = None) -> list[dict]:
    notes = load()
    if tag is not None:
        notes =[n for n in notes if n.get('tag') == tag]
    return list(notes.values())


def get_note_by_id(note_id: int) -> dict | None:
    notes = load()

    if not note_id in notes:
        return None
    return notes[note_id]


def update_note(note_id: int, date: dict) -> dict | None:
    notes = load()
    if not note_id in notes:
        return None
    notes[note_id] = {"id": note_id, **date}
    save(notes)

    return notes.get(note_id)


def delete_note(note_id: int) -> bool:
    notes = load()
    if not note_id in notes:
        return False
    del notes[note_id]

    return True
