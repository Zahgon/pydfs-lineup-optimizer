import csv
from pydfs_lineup_optimizer.exceptions import LineupOptimizerIncorrectCSV
from pydfs_lineup_optimizer.lineup_importer import CSVImporter
from pydfs_lineup_optimizer.player import Player


class FantasyDraftCSVImporter(CSVImporter):  # pragma: nocover
    def import_players(self):
        pass
