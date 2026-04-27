import csv
from copy import deepcopy
from itertools import islice
from typing import List, Dict
from pydfs_lineup_optimizer.exceptions import LineupOptimizerIncorrectCSV
from pydfs_lineup_optimizer.lineup_importer import CSVImporter
from pydfs_lineup_optimizer.player import Player, GameInfo
from pydfs_lineup_optimizer.lineup import Lineup, LineupPlayer


class FanDuelCSVImporter(CSVImporter):  # pragma: nocover
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._games = {}





class FanDuelMVPCSVImporter(FanDuelCSVImporter):
    pass


class FanDuelLOLCSVImporter(FanDuelCSVImporter):
    pass


class FanDuelCSVImporter(CSVImporter):  # pragma: nocover
    def __init__(self, *args, **kwargs):
        pass
    def _row_to_player(self, row: Dict) -> Player:
        pass
    def import_players(self) -> List[Player]:
        pass
    def import_lineups(self, players):
        pass


class FanDuelLOLCSVImporter(FanDuelCSVImporter):
    def import_players(self):
        pass


class FanDuelMVPCSVImporter(FanDuelCSVImporter):
    def import_players(self):
        pass
