import math
import random
from abc import ABC, abstractmethod
from dataclasses import dataclass, field


class Problem(ABC):
    @abstractmethod
    def random_state(self): ...

    @abstractmethod
    def neighbors(self, state): ...

    @abstractmethod
    def random_neighbor(self, state): ...

    @abstractmethod
    def cost(self, state) -> float: ...


@dataclass
class Result:
    state: object
    cost: float
    steps: int = 0
    history: list = field(default_factory=list)  

class NQUeens(Problem):
    def __init__(self,n):
        self.n=n

    def random_state(self):
        return tuple(random.randrange(self.n) for _ in range(self.n))
    def neighbors(self, s):
        for col in range(self.n):
            for row in range(self.n):
                if row!=s[col]:
                    yield s[:col]+(row,)+s[col+1] 

    def random_neighbor(self, s):
        col=random.randrange(self.n)
        row=random.choice([r for r in range(self.n) if r!=s[col]])
        return s[:col]+(row,)+s[col+1:]

    def cost(self, s):
        n,conficts=self.n,0

        for i in range(n):
            for j in range(i+1,n):
                if s[i]==s[j] or abs(s[i] -s[j])==j-i:
                    conficts+=1

        return conficts            


if __name__ == "__main__":
    random.seed(42)
    q =NQUeens(8)