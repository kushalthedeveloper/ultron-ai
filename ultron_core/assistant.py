"""Small deterministic intent router; no model-generated shell execution."""
from __future__ import annotations

from .notes import append_note, read_notes


def respond(message: str) -> str:
    text = message.strip()
    lowered = text.casefold()
    if not text:
        return "I didn't hear a request. Try: help, save note ..., or show notes."
    if lowered in {"help", "what can you do", "commands"}:
        return ("I can save and show local notes. The desktop app can search a folder "
                "for text in TXT, Markdown, HTML, CSV, JSON, XML and LOG files. "
                "Live web search and online AI need an internet connection.")
    if lowered.startswith("save note "):
        path = append_note(text[10:])
        return f"Saved locally to {path}."
    if lowered in {"show notes", "read notes", "my notes"}:
        return read_notes()
    return ("I can handle local notes and local-file search in this starter build. "
            "That request is not yet connected to an action.")
