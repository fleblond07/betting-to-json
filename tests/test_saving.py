import pytest

from domain.bet import BettingElement, PossibleOutcome, Strategy
from json_management.saving import (
    add_bet_to_json_data,
    betting_element_to_json_entry,
    get_next_id,
)


SAMPLE_DATA = {
    "total": 1,
    "safe": [
        {
            "id": 1,
            "team_1": "PSG",
            "team_2": "Milan",
            "odds_t1": 2.3,
            "odds_draw": 3.3,
            "odds_t2": 3.1,
            "result": "team_1",
            "choice": "team_1",
        }
    ],
    "risky": [],
    "empty": [{}],
}

NEW_BET = BettingElement(
    id=2,
    team_1="Lyon",
    team_2="Marseille",
    odds_t1=1.9,
    odds_draw=3.5,
    odds_t2=4.0,
    choice=PossibleOutcome.TEAM_2,
    result=None,
    strategy=Strategy.SAFE,
)


class TestBettingElementToJsonEntry:
    def test_excludes_strategy(self):
        entry = betting_element_to_json_entry(NEW_BET)
        assert "strategy" not in entry

    def test_includes_all_fields(self):
        entry = betting_element_to_json_entry(NEW_BET)
        assert entry["id"] == 2
        assert entry["team_1"] == "Lyon"
        assert entry["team_2"] == "Marseille"
        assert entry["odds_t1"] == 1.9
        assert entry["odds_draw"] == 3.5
        assert entry["odds_t2"] == 4.0
        assert entry["choice"] == "team_2"
        assert entry["result"] is None

    def test_none_result_and_choice(self):
        bet = BettingElement(
            id=1,
            team_1="A",
            team_2="B",
            odds_t1=1.5,
            odds_draw=3.0,
            odds_t2=2.0,
            choice=None,
            result=None,
            strategy=Strategy.RISKY,
        )
        entry = betting_element_to_json_entry(bet)
        assert entry["choice"] is None
        assert entry["result"] is None


class TestGetNextId:
    def test_returns_max_plus_one(self):
        assert get_next_id(SAMPLE_DATA, Strategy.SAFE) == 2

    def test_returns_one_when_empty(self):
        data = {"safe": [], "risky": [], "empty": [{}], "total": 0}
        assert get_next_id(data, Strategy.SAFE) == 1

    def test_returns_one_when_only_empty_entries(self):
        data = {"safe": [{}], "risky": [], "empty": [{}], "total": 0}
        assert get_next_id(data, Strategy.SAFE) == 1

    def test_risky_strategy(self):
        data = {
            "safe": [],
            "risky": [{"id": 3, "team_1": "X", "team_2": "Y"}],
            "empty": [{}],
            "total": 1,
        }
        assert get_next_id(data, Strategy.RISKY) == 4


class TestAddBetToJsonData:
    def test_appends_to_correct_strategy(self):
        import copy
        data = copy.deepcopy(SAMPLE_DATA)
        updated = add_bet_to_json_data(data, NEW_BET)
        assert len(updated["safe"]) == 2

    def test_does_not_touch_other_strategies(self):
        import copy
        data = copy.deepcopy(SAMPLE_DATA)
        updated = add_bet_to_json_data(data, NEW_BET)
        assert updated["risky"] == []

    def test_updates_total(self):
        import copy
        data = copy.deepcopy(SAMPLE_DATA)
        updated = add_bet_to_json_data(data, NEW_BET)
        assert updated["total"] == 2

    def test_total_counts_safe_and_risky_only(self):
        import copy
        data = copy.deepcopy(SAMPLE_DATA)
        risky_bet = BettingElement(
            id=1,
            team_1="X",
            team_2="Y",
            odds_t1=1.5,
            odds_draw=3.0,
            odds_t2=2.0,
            choice=None,
            result=None,
            strategy=Strategy.RISKY,
        )
        data["risky"] = []
        updated = add_bet_to_json_data(data, risky_bet)
        # safe: 1, risky: 1 = total 2
        assert updated["total"] == 2

    def test_entry_has_no_strategy_key(self):
        import copy
        data = copy.deepcopy(SAMPLE_DATA)
        updated = add_bet_to_json_data(data, NEW_BET)
        new_entry = updated["safe"][-1]
        assert "strategy" not in new_entry
