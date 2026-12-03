from ultron_core.assistant import respond
from ultron_core.indexer import search_files


def test_help_response_mentions_offline_limit():
    result = respond("help").casefold()
    assert "local" in result
    assert "internet" in result


def test_search_finds_text_and_ignores_unsupported(tmp_path):
    (tmp_path / "one.txt").write_text("ULTRON offline search", encoding="utf-8")
    (tmp_path / "two.bin").write_bytes(b"ULTRON offline search")
    matches = search_files(tmp_path, "offline")
    assert len(matches) == 1
    assert matches[0]["line"] == "1"


def test_search_empty_query_returns_no_results(tmp_path):
    (tmp_path / "one.txt").write_text("anything", encoding="utf-8")
    assert search_files(tmp_path, "  ") == []
