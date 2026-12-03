"""Bounded, read-only indexing for local text documents."""
from __future__ import annotations

from pathlib import Path

SUPPORTED_SUFFIXES = {".txt", ".md", ".html", ".htm", ".csv", ".json", ".xml", ".log"}
MAX_FILE_BYTES = 2_000_000


def search_files(root: str | Path, query: str, limit: int = 30) -> list[dict[str, str]]:
    """Search supported local text files without following symlinks."""
    base = Path(root).expanduser().resolve()
    needle = query.casefold().strip()
    if not needle or not base.is_dir():
        return []
    results: list[dict[str, str]] = []
    for path in base.rglob("*"):
        if len(results) >= max(1, min(limit, 100)):
            break
        try:
            if path.is_symlink() or not path.is_file() or path.suffix.casefold() not in SUPPORTED_SUFFIXES:
                continue
            if path.stat().st_size > MAX_FILE_BYTES:
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            for number, line in enumerate(text.splitlines(), 1):
                if needle in line.casefold():
                    results.append({"path": str(path), "line": str(number), "text": line.strip()[:500]})
                    if len(results) >= limit:
                        break
        except (OSError, PermissionError):
            continue
    return results
