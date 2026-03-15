import json
from unittest.mock import patch

from flow.input_management import user_select_betting_mode


def _make_inputs(*values):
    it = iter(values)
    return lambda _: next(it)


class TestUserChoiceMode:
    def test_read_mode(self, monkeypatch):
        inputs = iter(["read", "", "all"])
        monkeypatch.setattr("builtins.input", lambda _: next(inputs))
        user_select_betting_mode()

    def test_place_mode(self, monkeypatch, tmp_path):
        file = tmp_path / "bets.json"
        file.write_text(
            json.dumps({"total": 0, "safe": [], "risky": [], "empty": [{}]})
        )
        inputs = _make_inputs("place", str(file), "A", "B", "1.5", "3.0", "2.0", "safe", "")
        monkeypatch.setattr("builtins.input", inputs)
        from domain.bet import BettingElement
        result = user_select_betting_mode()
        assert isinstance(result, BettingElement)

    def test_modify_mode(self, monkeypatch):
        monkeypatch.setattr("builtins.input", lambda _: "modify")
        assert user_select_betting_mode() == "modify"
