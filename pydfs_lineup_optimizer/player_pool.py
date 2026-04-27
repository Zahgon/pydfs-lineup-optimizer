from typing import FrozenSet, List, Optional, Set, Union, Iterable, Dict, DefaultDict
from collections import defaultdict
from itertools import chain
from pydfs_lineup_optimizer.settings import BaseSettings
from pydfs_lineup_optimizer.player import Player, GameInfo
from pydfs_lineup_optimizer.exceptions import LineupOptimizerException
from pydfs_lineup_optimizer.utils import link_players_with_positions, ratio, list_intersection
from pydfs_lineup_optimizer.settings import LineupPosition


DirtyPlayer = Union[Player, str]


class BaseFilter:
    def filter(self, player: Player, include_not_matched: bool = True) -> bool:
        raise NotImplemented


class PlayerFilter(BaseFilter):
    def __init__(
            self,
            from_value: float = 0,
            to_value: Optional[float] = None,
            positions: Optional[Iterable[str]] = None,
            teams: Optional[Iterable[str]] = None,
            filter_by: str = 'fppg',
    ):
        assert filter_by in ('fppg', 'efficiency', 'salary')
        self.from_value = from_value
        self.to_value = to_value
        self.positions = frozenset(positions or [])
        self.teams = frozenset(teams or [])
        self.filter_by = filter_by



class PlayerPool:
    def __init__(self, settings: BaseSettings):
        self._settings = settings
        self._remaining_positions = settings.positions[:]
        self._players: List[Player] = []
        self._players_by_name: DefaultDict[str, List[Player]] = defaultdict(list)
        self._players_by_id: Dict[str, Player] = {}
        self._exclude_teams: Set[str] = set()
        self._locked_players: Dict[Player, Optional[LineupPosition]] = {}
        self._player_filters: List[BaseFilter] = []
        self.with_injured = False
        self.search_threshold = 0.8
        self.removed_players: Set[Player] = set()






























