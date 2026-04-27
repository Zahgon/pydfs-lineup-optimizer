from typing import List, Type, Iterable, Tuple
from pydfs_lineup_optimizer.player import LineupPlayer
from pydfs_lineup_optimizer.lineup_printer import BaseLineupPrinter, LineupPrinter


class Lineup:
    def __init__(self, players: Iterable[LineupPlayer], printer: Type[BaseLineupPrinter] = LineupPrinter):
        self.players = tuple(players)
        self.printer = printer()

    def __iter__(self):
        return iter(self.players)

    def __contains__(self, item):
        return item in self.players

    def __str__(self):
        return self.printer.print_lineup(self)

    def __repr__(self):
        return 'Lineup: projection %s, budget %s' % (self.fantasy_points_projection, self.salary_costs)

    def __hash__(self):
        return hash(self.__key())

    def __eq__(self, other):
        if isinstance(other, Lineup):
            return self.__key() == other.__key()
        return NotImplemented






