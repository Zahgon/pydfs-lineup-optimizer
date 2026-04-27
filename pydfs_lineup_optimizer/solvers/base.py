from typing import TypeVar, Any, List, Iterable, Optional, TYPE_CHECKING


if TYPE_CHECKING:
    from pydfs_lineup_optimizer.player import Player


Self = TypeVar('Self', bound='Solver')


class Solver:  # pragma: no cover
    def setup_solver(self) -> None:
        pass

    def set_objective(self, variables: Iterable[Any], coefficients: Iterable[float]):
        pass

    def add_variable(self, name: str, min_value: Optional[int] = None, max_value: Optional[int] = None) -> Any:
        pass

    def add_constraint(self, variables: Iterable[Any], coefficients: Optional[Iterable[float]], sign: str, rhs: float,
                       name: Optional[str] = None):
        pass

    def solve(self) -> List[Any]:
        pass

    def copy(self) -> Self:
        pass

