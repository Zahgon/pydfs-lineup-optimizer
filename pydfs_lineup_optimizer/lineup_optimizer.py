from collections import OrderedDict
from itertools import chain
from math import ceil
from typing import FrozenSet, Type, Generator, Tuple, Optional, List, Dict, Set, Iterable
from pydfs_lineup_optimizer.lineup import Lineup
from pydfs_lineup_optimizer.solvers import Solver, SolverInfeasibleSolutionException
from pydfs_lineup_optimizer.exceptions import LineupOptimizerException, LineupOptimizerIncorrectTeamName, \
    LineupOptimizerIncorrectPositionName, GenerateLineupException
from pydfs_lineup_optimizer.lineup_importer import CSVImporter
from pydfs_lineup_optimizer.settings import BaseSettings
from pydfs_lineup_optimizer.player import Player, LineupPlayer, GameInfo
from pydfs_lineup_optimizer.utils import ratio, link_players_with_positions, get_remaining_positions, \
    show_deprecation_warning
from pydfs_lineup_optimizer.rules import *
from pydfs_lineup_optimizer.stacks import BaseGroup, BaseStack, Stack
from pydfs_lineup_optimizer.context import OptimizationContext
from pydfs_lineup_optimizer.statistics import Statistic
from pydfs_lineup_optimizer.exposure_strategy import BaseExposureStrategy, TotalExposureStrategy
from pydfs_lineup_optimizer.fantasy_points_strategy import BaseFantasyPointsStrategy, StandardFantasyPointsStrategy, \
    RandomFantasyPointsStrategy
from pydfs_lineup_optimizer.solvers import get_default_solver
from pydfs_lineup_optimizer.player_pool import PlayerPool


BASE_RULES = {
    TotalPlayersRule, LineupBudgetRule, PositionsRule, MaxFromOneTeamRule, LockedPlayersRule,
    UniquePlayerRule, UniqueLineupRule, TotalTeamsRule, GenericStacksRule, MinExposureRule, MinGamesRule,
}


class LineupOptimizer:
    def __init__(self, settings: Type[BaseSettings], solver: Type[Solver] = get_default_solver()):
        self._settings = settings()
        self.player_pool = PlayerPool(self._settings)
        self._csv_importer = None  # type: Optional[Type[CSVImporter]]
        self._rules = BASE_RULES.copy()  # type: Set[Type[OptimizerRule]]
        self._min_deviation = 0.0
        self._max_deviation = 0.12
        self.players_from_one_team = {}  # type: Dict[str, int]
        self.players_with_same_position = {}  # type: Dict[str, int]
        self.min_salary_cap = None  # type: Optional[float]
        self.max_repeating_players = None  # type: Optional[int]
        self._solver_class = solver
        self.max_projected_ownership = None  # type: Optional[float]
        self.min_projected_ownership = None  # type: Optional[float]
        self.opposing_teams_position_restriction = None  # type: Optional[Tuple[List[str], List[str]]]
        self.spacing_positions = None  # type: Optional[List[str]]
        self.spacing = None  # type: Optional[int]
        self.default_team_exposure = None  # type: Optional[float]
        self.teams_exposures = None  # type: Optional[Dict[str, float]]
        self.teams_exposure_strategy = None  # type: Optional[Type[BaseExposureStrategy]]
        self.team_stacks_for_positions = None  # type: Optional[List[str]]
        self.same_team_restrict_positions = None  # type: Optional[Tuple[Tuple[str, str], ...]]
        self.opposing_team_force_positions = None  # type: Optional[Tuple[Tuple[str, str], ...]]
        self.opposing_teams_max_allowed = 0
        self.min_teams = None  # type: Optional[int]
        self.max_teams = None  # type: Optional[int]
        self.stacks = []  # type: List[BaseStack]
        self.min_starters = None  # type: Optional[int]
        self.last_context = None  # type: Optional[OptimizationContext]
        self.fantasy_points_strategy = StandardFantasyPointsStrategy()  # type: BaseFantasyPointsStrategy















    def set_deviation(self, min_deviation: float, max_deviation: float):
        """
        Set deviation ranges for randomness mode
        """
        pass




    def load_players_from_csv(self, filename: str):
        """
        Load player list from CSV file with passed filename.
        """
        pass








    def find_players(self, name: str) -> List[Player]:
        """
        Return list of players with similar name.
        """
        pass

























