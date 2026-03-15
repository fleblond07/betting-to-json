from typing import Any

from domain.bet import BettingElement, Strategy


def betting_element_to_json_entry(bet: BettingElement) -> dict[str, Any]:
    return {
        "id": bet.id,
        "team_1": bet.team_1,
        "team_2": bet.team_2,
        "odds_t1": bet.odds_t1,
        "odds_draw": bet.odds_draw,
        "odds_t2": bet.odds_t2,
        "result": bet.result.value if bet.result else None,
        "choice": bet.choice.value if bet.choice else None,
    }


def get_next_id(existing_data: dict[str, Any], strategy: Strategy) -> int:
    bets = [b for b in existing_data.get(strategy.value, []) if b]
    if not bets:
        return 1
    return max(b["id"] for b in bets) + 1


def add_bet_to_json_data(
    existing_data: dict[str, Any],
    bet: BettingElement,
) -> dict[str, Any]:
    entry = betting_element_to_json_entry(bet)
    existing_data[bet.strategy.value].append(entry)

    total = 0
    for strategy in (Strategy.SAFE, Strategy.RISKY):
        total += sum(1 for b in existing_data.get(strategy.value, []) if b)
    existing_data["total"] = total

    return existing_data
