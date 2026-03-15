from typing import Optional

from domain.bet import BettingElement
from json_management.open import read_json_file
from json_management.saving import add_bet_to_json_data
from json_management.write import write_json_file
from place.input import collect_bet_input
from rich.console import Console

console = Console()


def start_place_mode(
    filename: Optional[str] = "app/json/default_json.json",
) -> BettingElement:
    if not filename:
        filename = "app/json/default_json.json"

    existing_data = read_json_file(file_name=filename)
    new_bet = collect_bet_input(existing_data)
    updated_data = add_bet_to_json_data(existing_data, new_bet)
    write_json_file(file_name=filename, data=updated_data)
    console.print(f"Bet placed: {new_bet.team_1} vs {new_bet.team_2} ({new_bet.strategy.value})")
    return new_bet
