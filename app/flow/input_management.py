from domain.mode import BettingMode
from domain.bet import Strategy
from read import start_read_mode
from place import start_place_mode
from modify import start_modify_mode


def user_select_betting_mode():
    mode = input("What would you like to do (read, place, modify)")
    match BettingMode(mode):
        case BettingMode.READ:
            filename = input("What is the filename you're using?") or None
            strategy_input = (
                input("Filter by strategy? (safe, risky, empty, all) [default: all]: ")
                or "all"
            ).strip()
            strategy = Strategy(strategy_input)
            return start_read_mode(filename=filename, strategy=strategy)
        case BettingMode.PLACE:
            filename = input("What is the filename you're using?") or None
            return start_place_mode(filename=filename)
        case BettingMode.MODIFY:
            return start_modify_mode()
