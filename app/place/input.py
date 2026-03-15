from typing import Any

from pydantic import ValidationError

from domain.bet import BettingElement, PossibleOutcome, Strategy
from json_management.saving import get_next_id


def collect_bet_input(existing_data: dict[str, Any]) -> BettingElement:
    team_1 = input("Team 1: ").strip()
    team_2 = input("Team 2: ").strip()
    odds_t1 = float(input("Odds team 1: ").strip())
    odds_draw = float(input("Odds draw: ").strip())
    odds_t2 = float(input("Odds team 2: ").strip())
    strategy_input = input("Strategy (safe, risky, empty): ").strip()
    strategy = Strategy(strategy_input)
    choice_input = input("Choice (team_1, team_2, draw) [leave blank if undecided]: ").strip()
    choice = PossibleOutcome(choice_input) if choice_input else None

    bet_id = get_next_id(existing_data, strategy)

    try:
        return BettingElement(
            id=bet_id,
            team_1=team_1,
            team_2=team_2,
            odds_t1=odds_t1,
            odds_draw=odds_draw,
            odds_t2=odds_t2,
            choice=choice,
            result=None,
            strategy=strategy,
        )
    except ValidationError as e:
        raise ValueError(f"Invalid bet data: {e}") from e
