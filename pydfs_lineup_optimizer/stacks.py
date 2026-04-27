from abc import ABCMeta, abstractmethod
from math import floor
from uuid import uuid4
from typing import List, Optional, Tuple, Dict, Union, cast, TYPE_CHECKING
from itertools import chain
from collections import Counter, defaultdict
from pydfs_lineup_optimizer import Player
from pydfs_lineup_optimizer.exceptions import LineupOptimizerException, LineupOptimizerIncorrectTeamName, \
    LineupOptimizerIncorrectPositionName
from pydfs_lineup_optimizer.utils import get_players_grouped_by_teams, list_intersection


if TYPE_CHECKING:  # pragma: no cover
    from pydfs_lineup_optimizer.lineup_optimizer import LineupOptimizer


class OptimizerGroup:
    def __init__(
            self,
            players: List[Player],
            min_from_group: Optional[int] = None,
            max_from_group: Optional[int] = None,
    ):
        self.players = players
        self.min_from_group = min_from_group
        self.max_from_group = max_from_group


class BaseGroup(metaclass=ABCMeta):
    def __init__(
            self,
            max_exposure: Optional[float] = None,
            depends_on: Optional[Player] = None,
            min_from_group: Optional[int] = None,
            max_from_group: Optional[int] = None,
            strict_depend: bool = True,
            parent: Optional['BaseGroup'] = None,
    ):
        self.uuid = uuid4()
        self.max_exposure = max_exposure
        self.parent = parent
        self.depends_on = depends_on
        self.strict_depend = strict_depend
        self.min_from_group = min_from_group
        self.max_from_group = max_from_group

    @abstractmethod
    def get_all_players_groups(self) -> List[OptimizerGroup]:
        pass


class PlayersGroup(BaseGroup):
    def __init__(
            self,
            players: List[Player],
            min_from_group: Optional[int] = None,
            max_from_group: Optional[int] = None,
            max_exposure: Optional[float] = None,
            depends_on: Optional[Player] = None,
            strict_depend: bool = True,
            parent: Optional[BaseGroup] = None,
    ):
        if min_from_group is None and max_from_group is None:
            min_from_group = len(players)
        super().__init__(
            max_exposure=max_exposure,
            parent=parent,
            min_from_group=min_from_group,
            max_from_group=max_from_group,
            depends_on=depends_on,
            strict_depend=strict_depend,
        )
        self.players = list(set(players))


    def __str__(self):
        return 'Group: %s' % ','.join(player.full_name for player in self.players)


class NestedPlayersGroup(BaseGroup):
    def __init__(
            self,
            groups: List[PlayersGroup],
            min_from_group: Optional[int] = None,
            max_from_group: Optional[int] = None,
            max_exposure: Optional[float] = None,
            parent: Optional[BaseGroup] = None,
    ):
        if min_from_group is None and max_from_group is None:
            min_from_group = len(groups)
        super().__init__(
            max_exposure=max_exposure,
            parent=parent,
            min_from_group=min_from_group,
            max_from_group=max_from_group,
        )
        self.groups = groups



class OptimizerStack:
    def __init__(self, groups: List[BaseGroup], can_intersect=False):
        self.groups = groups
        self.uuid = uuid4()
        self.can_intersect = can_intersect



class BaseStack(metaclass=ABCMeta):
    @abstractmethod
    def validate(self, optimizer: 'LineupOptimizer') -> None:
        pass

    @abstractmethod
    def build_stacks(self, players: List[Player], optimizer: 'LineupOptimizer') -> List[OptimizerStack]:
        pass


class Stack(BaseStack):
    def __init__(self, groups: List[BaseGroup]):
        self.groups = groups


    def validate(self, optimizer: 'LineupOptimizer') -> None:
        pass


class TeamStack(BaseStack):
    def __init__(
            self,
            size: int,
            for_teams: Optional[List[str]] = None,
            for_positions: Optional[List[str]] = None,
            spacing: Optional[int] = None,
            max_exposure: Optional[float] = None,
            max_exposure_per_team: Optional[Dict[str, float]] = None,
    ):
        self.size = size
        self.for_teams = for_teams
        self.for_positions = for_positions
        self.spacing = spacing
        self.max_exposure = max_exposure
        self.max_exposure_per_team = max_exposure_per_team or {}




class PositionsStack(BaseStack):
    def __init__(
            self,
            positions: List[Union[str, Tuple[str, ...]]],
            for_teams: Optional[List[str]] = None,
            max_exposure: Optional[float] = None,
            max_exposure_per_team: Optional[Dict[str, float]] = None,
    ):
        formatted_positions_stacks = tuple(
            [cast(Tuple[str, ...], (position,) if isinstance(position, str) else tuple(position))
             for position in positions]
        )
        self.positions = formatted_positions_stacks
        self.for_teams = for_teams
        self.max_exposure = max_exposure
        self.max_exposure_per_team = max_exposure_per_team or {}




class GameStack(BaseStack):
    def __init__(
            self,
            size: int,
            max_exposure: Optional[float] = None,
            min_from_team: int = 1,
    ):
        self.size = size
        self.max_exposure = max_exposure
        self.min_from_team = min_from_team


