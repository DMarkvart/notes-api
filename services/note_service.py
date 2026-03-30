from storage.json_storage import load, save


def create_note(data: dict) -> dict:
    notes = load()
    note_id = max(notes.keys(), default=0) + 1
    note = {"id": note_id, **data}

    notes[note_id] = note

    save(notes)
    return note
