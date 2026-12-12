import math
import random
from abc import ABC, abstractmethod
from dataclasses import dataclass, field


class Problem(ABC):

    @abstractmethod
    def random_state(self):
        ...

    @abstractmethod
    def neighbors(self, state):
        ...

    @abstractmethod
    def random_neighbor(self, state):
        ...

    @abstractmethod
    def cost(self, state) -> float:
        ...    


@dataclass
class Result:
    state: object
    cost: float
    steps: int = 0
    history: list = field(default_factory=list)


r = Result(state=(1, 2), cost=0)

print(r.state)
print(r.cost)
print(r.steps)
print(r.history)

def hill_climbing(problem, start=None, max_steps=1000, max_sideways=0):
    state = start if start is not None else problem.random_state()
    cur_cost=problem.cost(state)
    history,sideways=[cur_cost],0
    for step in range(1,max_steps+1):
        best_nbr,best_cost=None,math.inf
        for nbr in problem.neighbors(state):
            c=problem.cost(nbr)
            if c<best_cost:
                best_nbr,best_cost=nbr,c


        if best_nbr is None or best_cost>cur_cost:
            break 
        if best_cost == cur_cost:  # plateau
            sideways += 1
            if sideways > max_sideways:
                break
        else:
            sideways = 0

        state, cur_cost = best_nbr, best_cost
        history.append(cur_cost)
        if cur_cost == 0:  # optional early exit if 0 is the known optimum
            break
    return Result(state, cur_cost, step, history)       
