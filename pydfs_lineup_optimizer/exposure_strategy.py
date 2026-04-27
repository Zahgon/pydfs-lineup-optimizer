from collections import defaultdict
from typing import Dict, List


class BaseExposureStrategy:
    def __init__(self, exposures: Dict[str, float], total_lineups: int) -> None:
        self.exposures = exposures
        self.total_lineups = total_lineups
        self.used_vars = defaultdict(int)  # type: Dict[str, int]


    def is_reached_exposure(self, var: str) -> bool:
        pass


class TotalExposureStrategy(BaseExposureStrategy):
    pass


class AfterEachExposureStrategy(BaseExposureStrategy):
    def __init__(self, exposures, total_lineups):
        super().__init__(exposures, total_lineups)
        self.current_iteration = 0




class AfterEachExposureStrategy(BaseExposureStrategy):
    def __init__(self, exposures, total_lineups):
        pass
    def set_used(self, variables: List[str]):
        pass
    def is_reached_exposure(self, var):
        pass


class BaseExposureStrategy:
    def __init__(self, exposures: Dict[str, float], total_lineups: int) -> None:
        pass
    def set_used(self, variables: List[str]):
        pass
    def is_reached_exposure(self, var: str) -> bool:
        pass


class TotalExposureStrategy(BaseExposureStrategy):
    def is_reached_exposure(self, var):
        pass
