"""Local-only notes storage."""
from __future__ import annotations

import os
from pathlib import Path


def notes_path() -> Path:
    root = Path(os.environ.get("LOCALAPPDATA", Path.home() / ".local" / "share"))
    return root / "ULTRON" / "notes.txt"


def append_note(note: str) -> Path:
    value = note.strip()
    if not value:
        raise ValueError("Note cannot be empty.")
    if len(value) > 4000:
        raise ValueError("Note is too long (maximum 4000 characters).")
    target = notes_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("a", encoding="utf-8") as stream:
        stream.write(value.replace("\r", " ").replace("\n", " ") + "\n")
    return target


def read_notes() -> str:
    target = notes_path()
    if not target.exists():
        return "No notes saved yet."
    return target.read_text(encoding="utf-8")
