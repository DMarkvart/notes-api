from fastapi import APIRouter, HTTPException, status
from schemas.note import NoteResponse, NoteCreate
from services.note_service import (get_note_by_id, get_all_notes, update_note,
                                   delete_note, create_note)

router = APIRouter(prefix="/notes", tags=["notes"])


@router.get("/{note_id}", response_model=NoteResponse, status_code=status.HTTP_200_OK)
def get_note(note_id: int) -> NoteResponse:
    note = get_note_by_id(note_id)
    if not note:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Note not found")
    return note


@router.get("", response_model=list[NoteResponse], status_code=status.HTTP_200_OK)
def get_all(tag: str | None = None) -> list[NoteResponse]:
    return get_all_notes(tag=tag)


@router.post("", response_model=NoteResponse, status_code=status.HTTP_201_CREATED)
def create(note: NoteCreate) -> NoteResponse:
    return create_note(note.model_dump())


@router.put("/{note_id}", response_model=NoteResponse, status_code=status.HTTP_200_OK)
def update(note_id: int, note: NoteCreate) -> NoteResponse:
    response = update_note(note_id, note.model_dump())
    if response is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Note not found")
    return response


@router.delete("/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(note_id: int) -> None:
    ok = delete_note(note_id)

    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Note not found")
