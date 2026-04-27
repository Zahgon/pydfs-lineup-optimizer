from copy import deepcopy
from typing import Type
from pydfs_lineup_optimizer.sites.fanduel.classic.importer import FanDuelCSVImporter


def build_fanduel_single_game_importer(mvp=True, star=False, pro=False) -> Type[FanDuelCSVImporter]:
    class FanDuelSingleGameCSVImporter(FanDuelCSVImporter):  # pragma: nocover
    return FanDuelSingleGameCSVImporter


class FanDuelSingleGameHockeyCSVImporter(FanDuelCSVImporter):  # pragma: nocover
