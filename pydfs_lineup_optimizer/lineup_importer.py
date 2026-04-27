from typing import List, Dict, Any, Optional
from pydfs_lineup_optimizer.player import Player
from pydfs_lineup_optimizer.lineup import Lineup
from pydfs_lineup_optimizer.exceptions import LineupOptimizerIncorrectCSV


class CSVImporter:
    def __init__(self, filename: str):
        self.filename = filename

    def import_players(self) -> List[Player]:  # pragma: no cover
        raise NotImplementedError

    def import_lineups(self, players: List[Player]) -> List[Lineup]:  # pragma: no cover
        pass


