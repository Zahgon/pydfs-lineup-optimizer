from uuid import uuid4
from math import ceil
from collections import defaultdict, Counter
from itertools import product, groupby, permutations, chain
from typing import List, Dict, DefaultDict, Set, Tuple, Any, Optional, TYPE_CHECKING
from weakref import proxy
from pydfs_lineup_optimizer.solvers import Solver, SolverSign
from pydfs_lineup_optimizer.utils import list_intersection, get_positions_for_optimizer, get_remaining_positions, \
    get_players_grouped_by_teams
from pydfs_lineup_optimizer.lineup import Lineup
from pydfs_lineup_optimizer.player import Player, GameInfo
from pydfs_lineup_optimizer.context import OptimizationContext


if TYPE_CHECKING:  # pragma: no cover
    from pydfs_lineup_optimizer.lineup_optimizer import LineupOptimizer
    from pydfs_lineup_optimizer.stacks import BaseGroup


__all__ = [
    'OptimizerRule', 'Objective', 'UniqueLineupRule', 'TotalPlayersRule',
    'LineupBudgetRule', 'LockedPlayersRule', 'PositionsRule', 'TeamMatesRule', 'MaxFromOneTeamRule',
    'MinSalaryCapRule',
    'ProjectedOwnershipRule', 'UniquePlayerRule', 'LateSwapRule',
    'RestrictPositionsForOpposingTeam', 'RosterSpacingRule', 'FanduelBaseballRosterRule',
    'TotalTeamsRule', 'FanduelSingleGameMaxQBRule',
    'RestrictPositionsForSameTeamRule', 'ForcePositionsForOpposingTeamRule', 'GenericStacksRule',
    'MinStartersRule', 'MinExposureRule', 'MinGamesRule', 'DraftKingsBaseballRosterRule',
    'DraftKingsTiersRule', 'TeamsExposureRule',
]


class OptimizerRule:
    def __init__(self, optimizer: 'LineupOptimizer', players_dict: Dict[Player, Any], context: OptimizationContext):
        self.optimizer = proxy(optimizer)
        self.context = context
        self.players_dict = players_dict


    def apply(self, solver: Solver):
        pass

    def apply_for_iteration(self, solver: Solver, result: Optional[Lineup]):
        pass

    def post_optimize(self, solved_variables: List[str]):
        pass


class Objective(OptimizerRule):
    def __init__(self, optimizer, players_dict, context):
        super().__init__(optimizer, players_dict, context)
        self.fantasy_points_strategy = optimizer.fantasy_points_strategy



class UniqueLineupRule(OptimizerRule):
    def __init__(self, optimizer, players_dict, context):
        super().__init__(optimizer, players_dict, context)
        self.used_combinations = []  # type: List[Any]





class TotalPlayersRule(OptimizerRule):
    pass


class LineupBudgetRule(OptimizerRule):
    pass


class LockedPlayersRule(OptimizerRule):
    def __init__(self, optimizer, players_dict, context):
        super().__init__(optimizer, players_dict, context)
        exposures = {}
        for player, variable in players_dict.items():
            exposures[variable.name] = player.max_exposure if player.max_exposure is not None \
                else self.context.max_exposure
        self.max_exposure_strategy = context.exposure_strategy(
            exposures, self.context.total_lineups)




class PositionsRule(OptimizerRule):
    pass


class TeamMatesRule(OptimizerRule):
    pass


class MaxFromOneTeamRule(OptimizerRule):
    pass


class MinSalaryCapRule(OptimizerRule):
    pass


class ProjectedOwnershipRule(OptimizerRule):
    pass


class UniquePlayerRule(OptimizerRule):
    pass



class LateSwapRule(OptimizerRule):
    def __init__(self, optimizer, players_dict, context):
        super().__init__(optimizer, players_dict, context)
        self.current_iteration = 0
        self.lineups = context.existed_lineups



class GenericStacksRule(OptimizerRule):
    def __init__(self, optimizer, players_dict, context):
        super().__init__(optimizer, players_dict, context)
        self.stacks = list(chain.from_iterable(stack.build_stacks(context.players, optimizer)
                                               for stack in optimizer.stacks))
        self.with_exposures = any(stack.with_exposures for stack in self.stacks)
        exposures = {}
        for stack in self.stacks:
            for group in stack.groups:
                if group.max_exposure is None:
                    continue
                exposures[self._build_group_name(group)] = group.max_exposure
        self.exposure_strategy = context.exposure_strategy(
            exposures, self.context.total_lineups)







class MinExposureRule(OptimizerRule):
    def __init__(self, optimizer, players_dict, context):
        super().__init__(optimizer, players_dict, context)
        self.min_exposure_players = {
            player: round(player.min_exposure * context.total_lineups)
            for player in context.players if player.min_exposure
        }
        self.positions = {}  # type: Dict[Tuple[str, ...], int]
        if self.min_exposure_players:
            self.positions = get_positions_for_optimizer(optimizer.settings.positions, None)




class RestrictPositionsForOpposingTeam(OptimizerRule):
    MULTIPLIER = 1000



class RestrictPositionsForSameTeamRule(OptimizerRule):
    pass


class ForcePositionsForOpposingTeamRule(OptimizerRule):
    pass


class RosterSpacingRule(OptimizerRule):
    pass


class FanduelBaseballRosterRule(OptimizerRule):
    HITTERS = ('1B', '2B', '3B', 'SS', 'C', 'OF')
    MAXIMUM_HITTERS_FROM_ONE_TEAM = 4



class TotalTeamsRule(OptimizerRule):
    pass


class FanduelSingleGameMaxQBRule(OptimizerRule):
    pass


class MinStartersRule(OptimizerRule):
    pass


class MinGamesRule(OptimizerRule):
    pass


class DraftKingsBaseballRosterRule(OptimizerRule):
    HITTERS = ('1B', '2B', '3B', 'SS', 'C', 'OF')
    MAXIMUM_HITTERS_FROM_ONE_TEAM = 5



class DraftKingsTiersRule(OptimizerRule):
    pass



class TeamsExposureRule(OptimizerRule):
    def __init__(self, optimizer: 'LineupOptimizer', players_dict: Dict[Player, Any], context: OptimizationContext):
        super().__init__(optimizer, players_dict, context)
        exposures = {}
        for team in self.player_pool.available_teams:
            team_exposure = (optimizer.teams_exposures or {}).get(team, optimizer.default_team_exposure)
            if team_exposure is not None:
                exposures[team] = team_exposure
        exposure_strategy = optimizer.teams_exposure_strategy or context.exposure_strategy
        self.max_exposure_strategy = exposure_strategy(exposures, self.context.total_lineups)
        variables_by_team = defaultdict(list)
        for player, variable in players_dict.items():
            variables_by_team[player.team].append(variable)
        self.variables_by_team = variables_by_team



class DraftKingsBaseballRosterRule(OptimizerRule):
    HITTERS = ('1B', '2B', '3B', 'SS', 'C', 'OF')
    MAXIMUM_HITTERS_FROM_ONE_TEAM = 5
    def apply(self, solver):
        pass


class DraftKingsTiersRule(OptimizerRule):
    @staticmethod
    def sort_player(player):
        pass
    def apply(self, solver):
        pass


class FanduelBaseballRosterRule(OptimizerRule):
    HITTERS = ('1B', '2B', '3B', 'SS', 'C', 'OF')
    MAXIMUM_HITTERS_FROM_ONE_TEAM = 4
    def apply(self, solver):
        pass


class FanduelSingleGameMaxQBRule(OptimizerRule):
    def apply(self, solver):
        pass


class ForcePositionsForOpposingTeamRule(OptimizerRule):
    def apply(self, solver):
        pass


class GenericStacksRule(OptimizerRule):
    def __init__(self, optimizer, players_dict, context):
        pass
    def apply(self, solver):
        pass
    def apply_for_iteration(self, solver, result):
        pass
    @staticmethod
    def _build_group_name(group: 'BaseGroup'):
        pass
    def _create_constraints(self, solver: Solver,):
        pass
    def post_optimize(self, solved_variables):
        pass


class LateSwapRule(OptimizerRule):
    def __init__(self, optimizer, players_dict, context):
        pass
    def apply_for_iteration(self, solver, result):
        pass


class LineupBudgetRule(OptimizerRule):
    def apply(self, solver):
        pass


class LockedPlayersRule(OptimizerRule):
    def __init__(self, optimizer, players_dict, context):
        pass
    def apply_for_iteration(self, solver, result):
        pass
    def post_optimize(self, solved_variables: List[str]):
        pass


class MaxFromOneTeamRule(OptimizerRule):
    def apply(self, solver):
        pass


class MinExposureRule(OptimizerRule):
    def __init__(self, optimizer, players_dict, context):
        pass
    def apply_for_iteration(self, solver, result):
        pass
    def _create_constraints(self, solver: Solver) -> None:
        pass


class MinGamesRule(OptimizerRule):
    def apply(self, solver):
        pass


class MinSalaryCapRule(OptimizerRule):
    def apply(self, solver):
        pass


class MinStartersRule(OptimizerRule):
    def apply(self, solver):
        pass


class Objective(OptimizerRule):
    def __init__(self, optimizer, players_dict, context):
        pass
    def apply_for_iteration(self, solver, result):
        pass


class OptimizerRule:
    def __init__(self, optimizer: 'LineupOptimizer', players_dict: Dict[Player, Any], context: OptimizationContext):
        pass
    @property
    def player_pool(self):
        pass
    def apply(self, solver: Solver):
        pass
    def apply_for_iteration(self, solver: Solver, result: Optional[Lineup]):
        pass
    def post_optimize(self, solved_variables: List[str]):
        pass


class PositionsRule(OptimizerRule):
    def apply(self, solver):
        pass


class ProjectedOwnershipRule(OptimizerRule):
    def apply(self, solver):
        pass


class RestrictPositionsForOpposingTeam(OptimizerRule):
    MULTIPLIER = 1000
    def apply(self, solver):
        pass


class RestrictPositionsForSameTeamRule(OptimizerRule):
    def apply(self, solver):
        pass


class RosterSpacingRule(OptimizerRule):
    def apply(self, solver):
        pass


class TeamMatesRule(OptimizerRule):
    def apply(self, solver):
        pass


class TeamsExposureRule(OptimizerRule):
    def __init__(self, optimizer: 'LineupOptimizer', players_dict: Dict[Player, Any], context: OptimizationContext):
        pass
    def apply_for_iteration(self, solver, result):
        pass


class TotalPlayersRule(OptimizerRule):
    def apply(self, solver):
        pass


class TotalTeamsRule(OptimizerRule):
    def apply(self, solver):
        pass


class UniqueLineupRule(OptimizerRule):
    def __init__(self, optimizer, players_dict, context):
        pass
    @property
    def max_repeating_players(self):
        pass
    def apply(self, solver: Solver):
        pass
    def apply_for_iteration(self, solver, result):
        pass


class UniquePlayerRule(OptimizerRule):
    @staticmethod
    def sort_players(player_tuple):
        pass
    def apply(self, solver):
        pass
