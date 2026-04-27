from copy import deepcopy
from typing import Type
from pydfs_lineup_optimizer.sites.fanduel.classic.importer import FanDuelCSVImporter


def build_fanduel_single_game_importer(
    mvp=True, star=False, pro=False
) -> Type[FanDuelCSVImporter]:
    """Build a FanDuel single game importer class."""

    class FanDuelSingleGameCSVImporter(FanDuelCSVImporter):  # pragma: nocover
        pass

    return FanDuelSingleGameCSVImporter


class FanDuelSingleGameHockeyCSVImporter(FanDuelCSVImporter):  # pragma: nocover
    def import_players(self):
        pass
