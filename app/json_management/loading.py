from domain.bet import BettingList, Strategy, BettingElement
from typing import Any, Optional


def json_to_betting_list(
    content_to_load: dict[str, Any], strategy_name: Strategy
) -> Optional[BettingList]:
    if strategy_name is Strategy.ALL:
        list_of_bets = []
        for strategy_key in content_to_load.keys():
            if strategy_key == "total":
                continue
            for bet in content_to_load[strategy_key]:
                if bet:
                    list_of_bets.append({**bet, "strategy": strategy_key})
    else:
        list_of_bets = content_to_load[strategy_name.value]
    if not list_of_bets:
        return None

    if strategy_name is Strategy.ALL:
        return BettingList(
            bets=[BettingElement(**bet) for bet in list_of_bets if bet]
        )

    return BettingList(
        bets=[
            BettingElement(
                **bet,
                strategy=strategy_name.value,
            )
            for bet in list_of_bets
            if bet
        ]
    )
