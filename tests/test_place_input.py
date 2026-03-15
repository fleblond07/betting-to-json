from unittest.mock import patch

import pytest

from domain.bet import PossibleOutcome, Strategy
from place.input import collect_bet_input

SAMPLE_DATA = {
    "total": 0,
    "safe": [],
    "risky": [],
    "empty": [{}],
}


def _make_inputs(*values):
    it = iter(values)
    return lambda _: next(it)


class TestCollectBetInput:
    def test_basic_bet(self):
        inputs = _make_inputs("PSG", "Milan", "2.3", "3.3", "3.1", "safe", "team_1")
        with patch("builtins.input", inputs):
            bet = collect_bet_input(SAMPLE_DATA)

        assert bet.team_1 == "PSG"
        assert bet.team_2 == "Milan"
        assert bet.odds_t1 == 2.3
        assert bet.odds_draw == 3.3
        assert bet.odds_t2 == 3.1
        assert bet.strategy == Strategy.SAFE
        assert bet.choice == PossibleOutcome.TEAM_1
        assert bet.result is None

    def test_no_choice(self):
        inputs = _make_inputs("A", "B", "1.5", "3.0", "2.0", "risky", "")
        with patch("builtins.input", inputs):
            bet = collect_bet_input(SAMPLE_DATA)

        assert bet.choice is None

    def test_auto_id_assigned(self):
        data = {
            "total": 1,
            "safe": [{"id": 5, "team_1": "X", "team_2": "Y"}],
            "risky": [],
            "empty": [{}],
        }
        inputs = _make_inputs("Lyon", "Marseille", "1.9", "3.5", "4.0", "safe", "draw")
        with patch("builtins.input", inputs):
            bet = collect_bet_input(data)

        assert bet.id == 6

    def test_empty_strategy(self):
        inputs = _make_inputs("A", "B", "1.5", "3.0", "2.0", "empty", "")
        with patch("builtins.input", inputs):
            bet = collect_bet_input(SAMPLE_DATA)

        assert bet.strategy == Strategy.EMPTY
