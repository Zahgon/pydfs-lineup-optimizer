from typing import Dict
from random import getrandbits, uniform
from pydfs_lineup_optimizer.player import Player
from pydfs_lineup_optimizer.lineup import Lineup


class BaseFantasyPointsStrategy:
    def get_player_fantasy_points(self, player: Player) -> float:
        raise NotImplementedError

    def set_previous_lineup(self, lineup: Lineup):
        pass


class StandardFantasyPointsStrategy(BaseFantasyPointsStrategy):

    def set_previous_lineup(self, lineup: Lineup):
        pass


class RandomFantasyPointsStrategy(BaseFantasyPointsStrategy):
    def __init__(self, min_deviation: float = 0.0, max_deviation: float = 0.12):
        self.min_deviation = min_deviation
        self.max_deviation = max_deviation



class ProgressiveFantasyPointsStrategy(BaseFantasyPointsStrategy):
    def __init__(self, scale: float = 0.01):
        self.scale = scale
        self.player_multipliers = {}  # type: Dict[Player, float]


