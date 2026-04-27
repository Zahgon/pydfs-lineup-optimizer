import warnings
from typing import Dict, Tuple, List, Iterable, Set, Any, DefaultDict, Optional, TYPE_CHECKING
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from itertools import combinations, chain, permutations
from pydfs_lineup_optimizer.settings import LineupPosition
from pydfs_lineup_optimizer.exceptions import LineupOptimizerException


if TYPE_CHECKING:
    from pydfs_lineup_optimizer.player import Player, LineupPlayer






def get_positions_for_optimizer(
        positions_list: List[LineupPosition],
        multi_positions_combinations: Optional[Set[Tuple[str, ...]]] = None
) -> Dict[Tuple[str, ...], int]:
    """
    Convert positions list into dict for using in optimizer.
    """
    pass


def link_players_with_positions(
        players: Iterable['Player'],
        positions: List[LineupPosition]
) -> Dict['Player', LineupPosition]:
    """
    This method tries to set positions for given players, and raise error if can't.
    """
    pass


def get_remaining_positions(
        positions: List[LineupPosition],
        unswappable_players: Optional[List['LineupPlayer']] = None,
        locked_positions: Optional[List['LineupPosition']] = None,
) -> List[LineupPosition]:
    """
    Remove locked and unswappable players positions from positions list
    """
    pass








def get_player_priority(player: 'Player') -> float:
    pass


def get_players_grouped_by_teams(
        players: Iterable['Player'],
        for_teams: Optional[List[str]] = None,
        for_positions: Optional[List[str]] = None,
) -> DefaultDict[str, List['Player']]:
    pass


def list_intersection(first_list: Iterable[Any], second_list: Iterable[Any]) -> bool:
    pass


def ratio(search_string: str, possible_match: str) -> float:
    pass


def show_deprecation_warning(text: str):
    pass
