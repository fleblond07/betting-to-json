import json
from unittest.mock import patch

import pytest

from domain.bet import BettingElement, PossibleOutcome, Strategy
from place import start_place_mode


INITIAL_DATA = {
    "total": 1,
    "safe": [
        {
            "id": 1,
            "team_1": "PSG",
            "team_2": "Milan",
            "odds_t1": 2.3,
            "odds_draw": 3.34,
            "odds_t2": 3.1,
            "result": "team_1",
            "choice": "team_1",
        }
    ],
    "risky": [],
    "empty": [{}],
}


def _make_inputs(*values):
    it = iter(values)
    return lambda _: next(it)


class TestStartPlaceMode:
    def test_returns_betting_element(self, tmp_path):
        file = tmp_path / "bets.json"
        file.write_text(json.dumps(INITIAL_DATA))

        inputs = _make_inputs("Lyon", "Marseille", "1.9", "3.5", "4.0", "safe", "team_2")
        with patch("builtins.input", inputs):
            result = start_place_mode(filename=str(file))

        assert isinstance(result, BettingElement)
        assert result.team_1 == "Lyon"
        assert result.team_2 == "Marseille"
        assert result.strategy == Strategy.SAFE
        assert result.choice == PossibleOutcome.TEAM_2
        assert result.result is None

    def test_persists_bet_to_file(self, tmp_path):
        file = tmp_path / "bets.json"
        file.write_text(json.dumps(INITIAL_DATA))

        inputs = _make_inputs("Lyon", "Marseille", "1.9", "3.5", "4.0", "safe", "team_2")
        with patch("builtins.input", inputs):
            start_place_mode(filename=str(file))

        saved = json.loads(file.read_text())
        assert len(saved["safe"]) == 2
        assert saved["safe"][1]["team_1"] == "Lyon"

    def test_total_updated(self, tmp_path):
        file = tmp_path / "bets.json"
        file.write_text(json.dumps(INITIAL_DATA))

        inputs = _make_inputs("A", "B", "1.5", "3.0", "2.0", "risky", "")
        with patch("builtins.input", inputs):
            start_place_mode(filename=str(file))

        saved = json.loads(file.read_text())
        assert saved["total"] == 2

    def test_default_filename_used_when_none(self, monkeypatch):
        called_with = {}

        def fake_read(file_name):
            called_with["read"] = file_name
            return {
                "total": 0,
                "safe": [],
                "risky": [],
                "empty": [{}],
            }

        def fake_write(file_name, data):
            called_with["write"] = file_name

        monkeypatch.setattr("place.read_json_file", fake_read)
        monkeypatch.setattr("place.write_json_file", fake_write)

        inputs = _make_inputs("A", "B", "1.5", "3.0", "2.0", "safe", "")
        with patch("builtins.input", inputs):
            start_place_mode(filename=None)

        assert called_with["read"] == "app/json/default_json.json"
        assert called_with["write"] == "app/json/default_json.json"

    def test_id_auto_incremented(self, tmp_path):
        file = tmp_path / "bets.json"
        file.write_text(json.dumps(INITIAL_DATA))

        inputs = _make_inputs("Lyon", "Marseille", "1.9", "3.5", "4.0", "safe", "")
        with patch("builtins.input", inputs):
            result = start_place_mode(filename=str(file))

        assert result.id == 2
