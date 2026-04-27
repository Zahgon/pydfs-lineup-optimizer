from typing import TYPE_CHECKING, DefaultDict, Dict
from collections import Counter, defaultdict, OrderedDict
from itertools import chain
from pydfs_lineup_optimizer.player import LineupPlayer


if TYPE_CHECKING:
    from pydfs_lineup_optimizer.lineup_optimizer import LineupOptimizer


class Statistic:
    def __init__(self, optimizer: 'LineupOptimizer', with_excluded: bool = True):
        self.optimizer = optimizer
        if self.optimizer.last_context is not None:
            self.lineups = self.optimizer.last_context.get_lineups(with_excluded)
        else:
            self.lineups = []



