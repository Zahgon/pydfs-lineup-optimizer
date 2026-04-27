from copy import copy
from typing import cast, Optional, List, Union, Iterable
from pydfs_lineup_optimizer.solvers.base import Solver
from pydfs_lineup_optimizer.solvers.constants import SolverSign
from pydfs_lineup_optimizer.solvers.exceptions import SolverException, SolverInfeasibleSolutionException
try:
    from mip import Model, maximize, xsum, Var
    from mip.constants import MAXIMIZE, BINARY, INTEGER, OptimizationStatus
except ImportError:
    raise ImportError('You should install mip library before using this backend')


class MIPVariable:
    def __init__(
            self,
            name: str,
            min_value: Optional[int] = None,
            max_value: Optional[int] = None,
            multiplier: Optional[int] = None
    ):
        self.name = name
        self.min_value = min_value
        self.max_value = max_value
        self.multiplier = multiplier
        self.__cache = None



    def __mul__(self, other: int) -> 'MIPVariable':
        return MIPVariable(self.name, self.min_value, self.max_value, other)

    def __rmul__(self, other: int) -> 'MIPVariable':
        return self * other


class MIPConstraint:
    def __init__(
            self,
            variables: Iterable[MIPVariable],
            coefficients: Optional[Iterable[float]],
            sign: str,
            rhs: Union[float, MIPVariable],
            name: Optional[str] = None
    ):
        self.variables = variables
        self.coefficients = coefficients
        self.sign = sign
        self.rhs = rhs
        self.name = name

    def __str__(self):
        return f'{[var.name for var in self.variables]} {self.sign} {self.rhs}'



class MIPObjective:
    def __init__(self, variables: List[MIPVariable], coefficients: List[float]):
        self.variables = variables
        self.coefficients = coefficients



class MIPSolver(Solver):
    def __init__(self):
        self.model = None  # type: Optional[Model]
        self._vars = {}
        self._constraints = []
        self._objective = None






