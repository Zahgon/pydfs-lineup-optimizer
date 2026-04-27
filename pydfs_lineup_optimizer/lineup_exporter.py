import csv
from typing import Iterable, Callable, Dict, List, Tuple, TYPE_CHECKING


if TYPE_CHECKING:
    from pydfs_lineup_optimizer.lineup import Lineup
    from pydfs_lineup_optimizer.player import LineupPlayer


class LineupExporter:
    def __init__(self, lineups: Iterable["Lineup"]):
        self.lineups = lineups

    def export(
        self, filename: str, render_func: Callable[["LineupPlayer"], str] = None
    ):
        pass


class CSVLineupExporter(LineupExporter):
    EXTRA_COLUMNS = ("Budget", "FPPG")  # type: Tuple[str, ...]
    COLUMNS_MAPPING = {}  # type: Dict[str , str]


class FantasyDraftCSVLineupExporter(LineupExporter):
    pass


class YahooCSVLineupExporter(CSVLineupExporter):
    pass


class FanDuelCSVLineupExporter(CSVLineupExporter):
    EXTRA_COLUMNS = ()
    COLUMNS_MAPPING = {
        "MVP": "MVP - 2X Points",
        "STAR": "STAR - 1.5X Points",
        "PRO": "PRO - 1.2X Points",
        "CAPTAIN": "Captain - 1.5x Pts",
    }
