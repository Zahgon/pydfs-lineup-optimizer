from typing import List


class SolverException(Exception):
    pass


class SolverInfeasibleSolutionException(SolverException):
    def __init__(self, invalid_constraints: List[str]):
        self.invalid_constraints = invalid_constraints

