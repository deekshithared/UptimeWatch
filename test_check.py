import json
import pytest
from unittest.mock import Mock
import check


def test_check_site_up(monkeypatch):
    mock_response = Mock()
    mock_response.status_code = 200

    monkeypatch.setattr(
        check.requests,
        "get",
        lambda *args, **kwargs: mock_response
    )

    result = check.check_site("https://example.com")

    assert result["status"] == "UP"
    assert result["code"] == 200


def test_check_site_down(monkeypatch):
    def mock_get(*args, **kwargs):
        raise check.requests.exceptions.ConnectionError()

    monkeypatch.setattr(check.requests, "get", mock_get)

    result = check.check_site("https://invalid.example")

    assert result["status"] == "DOWN"
    assert result["code"] == "N/A"


def test_load_sites(tmp_path):
    sites_file = tmp_path / "sites.txt"

    sites_file.write_text(
        "https://google.com\n\nhttps://github.com\n"
    )

    result = check.load_sites(str(sites_file))

    assert result == [
        "https://google.com",
        "https://github.com"
    ]


def test_save_history(tmp_path):
    history_file = tmp_path / "history.json"

    results = [
        {
            "site": "https://example.com",
            "status": "UP",
            "code": 200,
            "time_ms": 10.5
        }
    ]

    check.save_history(results, str(history_file))

    with open(history_file, "r") as file:
        history = json.load(file)

    assert len(history) == 1
    assert history[0]["results"] == results