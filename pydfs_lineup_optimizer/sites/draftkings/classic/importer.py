import re
import csv
from itertools import islice
from datetime import datetime
from pytz import timezone
from typing import Dict, Optional, Tuple
from pydfs_lineup_optimizer.exceptions import LineupOptimizerIncorrectCSV
from pydfs_lineup_optimizer.lineup_importer import CSVImporter
from pydfs_lineup_optimizer.player import Player, LineupPlayer, GameInfo
from pydfs_lineup_optimizer.lineup import Lineup
from pydfs_lineup_optimizer.tz import get_timezone


class DraftKingsCSVImporter(CSVImporter):  # pragma: nocover
    LINEUP_PLAYER_ID_REGEX = r'.+\((?P<id>\d+)\)'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._games = {}  # type: Dict[Tuple[Optional[str], Optional[str]], GameInfo]




