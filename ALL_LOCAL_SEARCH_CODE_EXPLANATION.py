
# ============================================================
# LOCAL SEARCH TOOLKIT
# Hill Climbing, Random Restart Hill Climbing,
# Simulated Annealing, N-Queens and TSP
# All algorithms MINIMIZE cost (lower cost = better solution)
# ============================================================


# -------------------- IMPORT LIBRARIES --------------------

import utils.session
import math                         # Mathematical calculation করার জন্য
import random                       # Random number এবং random selection-এর জন্য
from abc import ABC, abstractmethod # Abstract class এবং abstract method তৈরির জন্য
from dataclasses import dataclass, field  # Data container class তৈরির জন্য


# ============================================================
# 1. PROBLEM CLASS (ABSTRACT BASE CLASS)
# ============================================================

class Problem(ABC):                 # Problem নামে abstract base class তৈরি

    @abstractmethod                 # Subclass-এ এই method অবশ্যই implement করতে হবে
    def random_state(self):         # Random starting state তৈরি করবে
        pass                        # এখানে implementation নেই

    @abstractmethod                 # Subclass-এ এই method implement করতে হবে
    def neighbors(self, state):     # সব possible neighboring state তৈরি করবে
        pass                        # এখানে implementation নেই

    @abstractmethod                 # Subclass-এ এই method implement করতে হবে
    def random_neighbor(self, state):  # একটি random neighbor তৈরি করবে
        pass                        # এখানে implementation নেই

    @abstractmethod                 # Subclass-এ এই method implement করতে হবে
    def cost(self, state):          # State-এর cost হিসাব করবে
        pass                        # এখানে implementation নেই


# ============================================================
# 2. RESULT CLASS
# ============================================================

@dataclass                           # Automatically constructor তৈরি করবে
class Result:                        # Algorithm-এর result সংরক্ষণের class

    state: object                    # Final best state সংরক্ষণ করবে
    cost: float                      # Final best cost সংরক্ষণ করবে
    steps: int = 0                   # মোট কতটি step হয়েছে
    history: list = field(default_factory=list)  # Best cost-এর history রাখবে


# ============================================================
# 3. HILL CLIMBING ALGORITHM
# ============================================================

def hill_climbing(problem, start=None, max_steps=1000, max_sideways=0):

    state = start if start is not None else problem.random_state()
    # Starting state দেওয়া থাকলে সেটি নেবে, না থাকলে random state তৈরি করবে

    cur_cost = problem.cost(state)
    # বর্তমান state-এর cost হিসাব করবে

    history = [cur_cost]
    # শুরুতে current cost history list-এ রাখবে

    sideways = 0
    # সমান cost-এর move কতবার হয়েছে তা গণনা করবে

    steps = 0
    # মোট iteration গণনা করার জন্য counter initialize করবে

    for step in range(1, max_steps + 1):
        # সর্বোচ্চ max_steps পর্যন্ত loop চালাবে

        steps = step
        # বর্তমান iteration number সংরক্ষণ করবে

        best_nbr = None
        # এখনো কোনো best neighbor পাওয়া যায়নি

        best_cost = math.inf
        # শুরুতে best cost infinity রাখবে

        for nbr in problem.neighbors(state):
            # বর্তমান state-এর সব neighbor পরীক্ষা করবে

            c = problem.cost(nbr)
            # প্রতিটি neighbor-এর cost হিসাব করবে

            if c < best_cost:
                # নতুন neighbor-এর cost আগের best cost-এর চেয়ে কম কি না পরীক্ষা

                best_nbr = nbr
                # কম cost-এর neighbor-কে best neighbor হিসেবে রাখবে

                best_cost = c
                # নতুন minimum cost সংরক্ষণ করবে

        if best_nbr is None or best_cost > cur_cost:
            # Neighbor না থাকলে অথবা সব neighbor খারাপ হলে loop বন্ধ করবে

            break
            # Local minimum পাওয়া গেলে algorithm থামবে

        if best_cost == cur_cost:
            # Best neighbor-এর cost current cost-এর সমান কি না পরীক্ষা

            sideways += 1
            # Equal-cost move-এর counter এক বাড়াবে

            if sideways > max_sideways:
                # Sideways move-এর limit অতিক্রম করেছে কি না পরীক্ষা

                break
                # Limit অতিক্রম করলে algorithm বন্ধ করবে

        else:
            # যদি নতুন neighbor-এর cost কম হয়

            sideways = 0
            # Sideways counter আবার শূন্য করবে

        state = best_nbr
        # Current state-কে নতুন best neighbor দিয়ে update করবে

        cur_cost = best_cost
        # Current cost-কে নতুন minimum cost দিয়ে update করবে

        history.append(cur_cost)
        # নতুন cost history list-এ সংরক্ষণ করবে

        if cur_cost == 0:
            # Cost শূন্য হয়েছে কি না পরীক্ষা করবে

            break
            # Zero-কে known optimum ধরে algorithm বন্ধ করবে

    return Result(state, cur_cost, steps, history)
    # Final state, cost, steps এবং history return করবে


# ============================================================
# 4. RANDOM-RESTART HILL CLIMBING
# ============================================================

def random_restart_hill_climbing(problem, restarts=50, target_cost=None, **hc_kwargs):

    best = None
    # এখন পর্যন্ত কোনো best result নেই

    total_steps = 0
    # সব restart-এর মোট steps গণনা করবে

    history = []
    # প্রতিটি restart-এর পর best cost সংরক্ষণ করবে

    for _ in range(restarts):
        # নির্দিষ্ট সংখ্যকবার Hill Climbing চালাবে

        res = hill_climbing(problem, **hc_kwargs)
        # নতুন random starting state দিয়ে Hill Climbing চালাবে

        total_steps += res.steps
        # বর্তমান run-এর steps total steps-এর সঙ্গে যোগ করবে

        if best is None or res.cost < best.cost:
            # প্রথম result অথবা আগের best-এর চেয়ে ভালো result কি না পরীক্ষা

            best = res
            # নতুন result-কে best result হিসেবে সংরক্ষণ করবে

        history.append(best.cost)
        # বর্তমান পর্যন্ত পাওয়া best cost history-তে রাখবে

        if target_cost is not None and best.cost <= target_cost:
            # নির্দিষ্ট target cost পাওয়া গেছে কি না পরীক্ষা

            break
            # Target পাওয়া গেলে restart বন্ধ করবে

    return Result(best.state, best.cost, total_steps, history)
    # সব restart-এর মধ্যে সেরা result return করবে


# ============================================================
# 5. SIMULATED ANNEALING ALGORITHM
# ============================================================

def simulated_annealing(problem, start=None, t_start=10.0,
                        t_end=1e-3, alpha=0.995,
                        iters_per_temp=100, target_cost=None):

    state = start if start is not None else problem.random_state()
    # Starting state দেওয়া থাকলে নেবে, না হলে random state তৈরি করবে

    cur_cost = problem.cost(state)
    # Starting state-এর cost হিসাব করবে

    best_state = state
    # প্রথম state-কে best state হিসেবে রাখবে

    best_cost = cur_cost
    # প্রথম cost-কে best cost হিসেবে রাখবে

    history = [best_cost]
    # প্রথম best cost history-তে সংরক্ষণ করবে

    steps = 0
    # মোট iteration counter শূন্য করবে

    T = t_start
    # Initial temperature সেট করবে

    while T > t_end:
        # Temperature শেষ সীমার চেয়ে বেশি থাকা পর্যন্ত loop চলবে

        for _ in range(iters_per_temp):
            # প্রতিটি temperature-এ নির্দিষ্ট সংখ্যক iteration চালাবে

            steps += 1
            # প্রতিটি iteration-এ step counter বাড়াবে

            nbr = problem.random_neighbor(state)
            # বর্তমান state থেকে একটি random neighbor তৈরি করবে

            c = problem.cost(nbr)
            # নতুন neighbor-এর cost হিসাব করবে

            delta = c - cur_cost
            # New cost থেকে current cost বাদ দিয়ে cost difference বের করবে

            if delta <= 0 or random.random() < math.exp(-delta / T):
                # ভালো move সরাসরি অথবা খারাপ move probability অনুযায়ী গ্রহণ করবে

                state = nbr
                # Current state-কে নতুন neighbor দিয়ে update করবে

                cur_cost = c
                # Current cost-কে নতুন cost দিয়ে update করবে

                if cur_cost < best_cost:
                    # নতুন current cost best cost-এর চেয়ে কম কি না পরীক্ষা

                    best_state = state
                    # নতুন state-কে best state হিসেবে সংরক্ষণ করবে

                    best_cost = cur_cost
                    # নতুন minimum cost সংরক্ষণ করবে

            if target_cost is not None and best_cost <= target_cost:
                # Target cost পাওয়া গেছে কি না পরীক্ষা করবে

                history.append(best_cost)
                # Final best cost history-তে সংরক্ষণ করবে

                return Result(best_state, best_cost, steps, history)
                # Target পাওয়া গেলে সঙ্গে সঙ্গে result return করবে

        history.append(best_cost)
        # প্রতিটি temperature-এর শেষে best cost সংরক্ষণ করবে

        T *= alpha
        # Geometric cooling: Temperature = Temperature * alpha

    return Result(best_state, best_cost, steps, history)
    # Final best state, cost, steps এবং history return করবে


# ============================================================
# 6. N-QUEENS PROBLEM
# ============================================================

class NQueens(Problem):
    # NQueens class Problem abstract class inherit করবে

    def __init__(self, n):
        # Constructor: Board-এর size গ্রহণ করবে

        self.n = n
        # Board-এ কতটি queen থাকবে তা সংরক্ষণ করবে

    def random_state(self):
        # Random starting arrangement তৈরি করবে

        return tuple(random.randrange(self.n) for _ in range(self.n))
        # প্রতিটি column-এর জন্য একটি random row নির্বাচন করে tuple return করবে

    def neighbors(self, s):
        # বর্তমান state থেকে সব possible neighbor তৈরি করবে

        for col in range(self.n):
            # প্রতিটি column একবার করে নির্বাচন করবে

            for row in range(self.n):
                # প্রতিটি possible row পরীক্ষা করবে

                if row != s[col]:
                    # Queen-এর বর্তমান row বাদ দেবে

                    yield s[:col] + (row,) + s[col + 1:]
                    # নির্বাচিত column-এর queen অন্য row-তে সরিয়ে নতুন state তৈরি করবে

    def random_neighbor(self, s):
        # একটি random neighboring state তৈরি করবে

        col = random.randrange(self.n)
        # একটি random column নির্বাচন করবে

        row = random.choice([r for r in range(self.n) if r != s[col]])
        # বর্তমান row বাদ দিয়ে একটি random row নির্বাচন করবে

        return s[:col] + (row,) + s[col + 1:]
        # Queen-এর position পরিবর্তন করে নতুন tuple return করবে

    def cost(self, s):
        # মোট attacking queen pairs গণনা করবে

        n = self.n
        # Board-এর size সংরক্ষণ করবে

        conflicts = 0
        # Conflict counter শূন্য থেকে শুরু করবে

        for i in range(n):
            # প্রতিটি queen নির্বাচন করবে

            for j in range(i + 1, n):
                # নির্বাচিত queen-এর পরের queen-গুলো পরীক্ষা করবে

                if s[i] == s[j] or abs(s[i] - s[j]) == j - i:
                    # একই row অথবা diagonal-এ আছে কি না পরীক্ষা করবে

                    conflicts += 1
                    # Attack করা প্রতিটি pair-এর জন্য cost এক বাড়াবে

        return conflicts
        # মোট conflict return করবে


# ============================================================
# 7. TSP PROBLEM USING 2-OPT
# ============================================================

class TSP(Problem):
    # TSP class Problem abstract class inherit করবে

    def __init__(self, n, seed=0):
        # Constructor: City সংখ্যা এবং random seed গ্রহণ করবে

        rng = random.Random(seed)
        # নির্দিষ্ট seed দিয়ে independent random generator তৈরি করবে

        self.pts = [(rng.random() * 100, rng.random() * 100) for _ in range(n)]
        # প্রতিটি city-এর জন্য 0 থেকে 100-এর মধ্যে random x,y coordinate তৈরি করবে

        self.n = n
        # মোট city সংখ্যা সংরক্ষণ করবে

    def random_state(self):
        # Random tour তৈরি করবে

        t = list(range(self.n))
        # সব city-এর index দিয়ে list তৈরি করবে

        random.shuffle(t)
        # City-গুলোর visiting order এলোমেলো করবে

        return tuple(t)
        # Random tour-কে tuple হিসেবে return করবে

    @staticmethod
    # এই method class instance-এর state ব্যবহার করে না

    def _two_opt(s, i, j):
        # Tour-এর একটি segment reverse করার function

        return s[:i] + s[i:j + 1][::-1] + s[j + 1:]
        # i থেকে j পর্যন্ত অংশ reverse করে নতুন tour তৈরি করবে

    def neighbors(self, s):
        # সব possible 2-opt neighboring tour তৈরি করবে

        for i in range(self.n - 1):
            # Segment-এর starting index নির্বাচন করবে

            for j in range(i + 1, self.n):
                # Segment-এর ending index নির্বাচন করবে

                yield self._two_opt(s, i, j)
                # 2-opt ব্যবহার করে একটি নতুন neighbor তৈরি করবে

    def random_neighbor(self, s):
        # একটি random 2-opt neighbor তৈরি করবে

        i, j = sorted(random.sample(range(self.n), 2))
        # দুটি আলাদা random index নির্বাচন করে ascending order-এ সাজাবে

        return self._two_opt(s, i, j)
        # নির্বাচিত segment reverse করে নতুন tour return করবে

    def cost(self, s):
        # সম্পূর্ণ tour-এর মোট distance হিসাব করবে

        return sum(
            math.dist(self.pts[s[k]], self.pts[s[(k + 1) % self.n]])
            # বর্তমান city থেকে পরবর্তী city-এর Euclidean distance বের করবে

            for k in range(self.n)
            # প্রতিটি city-এর জন্য distance হিসাব করবে
        )
        # সব distance যোগ করে total tour cost return করবে


# ============================================================
# 8. MAIN FUNCTION
# ============================================================

if __name__ == "__main__":
    # Python file সরাসরি run করলে এই অংশ execute হবে

    random.seed(42)
    # Random sequence repeatable করার জন্য seed সেট করবে


    # -------------------- N-QUEENS TEST --------------------

    print("=== 8-QUEENS PROBLEM ===")
    # N-Queens section-এর heading print করবে

    q = NQueens(8)
    # 8-Queens problem তৈরি করবে

    r = hill_climbing(q)
    # Basic Hill Climbing চালাবে

    print(f"Hill Climbing: cost={r.cost}, steps={r.steps}")
    # Hill Climbing-এর cost এবং steps print করবে

    r = hill_climbing(q, max_sideways=100)
    # সর্বোচ্চ 100টি sideways move allow করে Hill Climbing চালাবে

    print(f"HC + Sideways: cost={r.cost}, steps={r.steps}")
    # Sideways Hill Climbing-এর result print করবে

    r = random_restart_hill_climbing(q, restarts=100, target_cost=0)
    # সর্বোচ্চ 100 বার restart করে solution খুঁজবে

    print(f"Random Restart: cost={r.cost}, steps={r.steps}, state={r.state}")
    # Random Restart-এর final result print করবে

    r = simulated_annealing(q, t_start=2.0, alpha=0.99,
                            iters_per_temp=50, target_cost=0)
    # Simulated Annealing চালাবে এবং cost 0 পেলে থামবে

    print(f"Simulated Annealing: cost={r.cost}, steps={r.steps}, state={r.state}")
    # Simulated Annealing-এর final result print করবে


    # -------------------- TSP TEST --------------------

    print("\n=== TSP PROBLEM ===")
    # TSP section-এর heading print করবে

    tsp = TSP(30)
    # 30টি random city দিয়ে TSP problem তৈরি করবে

    r = hill_climbing(tsp)
    # TSP-এর জন্য Hill Climbing চালাবে

    print(f"Hill Climbing (2-opt): {r.cost:.2f}")
    # Tour-এর total distance দুই decimal place-এ print করবে

    r = random_restart_hill_climbing(tsp, restarts=20)
    # TSP-এর জন্য 20 বার Random Restart চালাবে

    print(f"Random Restart: {r.cost:.2f}")
    # Random Restart-এর tour distance print করবে

    r = simulated_annealing(tsp, t_start=50, alpha=0.99,
                            iters_per_temp=200)
    # TSP-এর জন্য Simulated Annealing চালাবে

    print(f"Simulated Annealing: {r.cost:.2f}")
    # Simulated Annealing-এর tour distance print করবে


# ============================================================
# END OF PROGRAM
# ============================================================
