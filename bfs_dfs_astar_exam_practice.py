"""
BFS | DFS | A*  --  EXAM PRACTICE PROBLEMS (every line commented)

Part 1: BFS  = core code + 5 problems
Part 2: DFS  = core code + 5 problems
Part 3: A*   = core code + 5 problems

Every section is SELF-CONTAINED: copy any one section into a new file and it runs.
How to practice: read the QUESTION, cover the code, write it yourself, then compare.
Memory trick:  BFS = queue + popleft  |  DFS = stack + pop  |  A* = heapq + f = g + h
"""


# ######################################################################
# PART 1 : BFS  (Breadth First Search)  queue, FIFO, fewest steps
# ######################################################################

# ======================================================================
# CORE BFS | Find the shortest path (fewest edges) from A to F
# ======================================================================
import utils.session
from collections import deque  # deque = fast queue
def bfs(graph, start, goal):  # find path start -> goal
    queue = deque([[start]])  # queue holds whole PATHS
    visited = set()  # nodes already explored
    while queue:  # loop until queue is empty
        path = queue.popleft()  # take FIRST path (FIFO)
        node = path[-1]  # last node = where I stand now
        if node == goal:  # reached the goal?
            return path  # yes: fewest-steps path found
        if node not in visited:  # skip nodes seen before
            visited.add(node)  # mark as seen
            for neighbor in graph[node]:  # look at each neighbour
                if neighbor not in visited:  # only new ones
                    queue.append(path + [neighbor])  # longer path, add to END
    return None  # queue empty: no path
graph = {'A': ['B', 'C'], 'B': ['A', 'D', 'E'],  # graph: node -> neighbours
         'C': ['A', 'F'], 'D': ['B'],  # C and D lists
         'E': ['B', 'F'], 'F': ['C', 'E']}  # E and F lists
print(bfs(graph, 'A', 'F'))  # ['A', 'C', 'F']

# ======================================================================
# BFS PROBLEM 1 | QUESTION: A robot is in a maze (0 = open, 1 = wall).
#   Find the MINIMUM number of steps from the top-left to the bottom-right.
#   Print -1 if there is no route.            Hint: BFS on a 2D grid.
# ======================================================================
from collections import deque  # queue for BFS
def maze_bfs(g, s, e):  # grid g, start s, end e
    R, C = len(g), len(g[0])  # rows, columns
    q = deque([(s, 0)])  # queue of (cell, steps)
    seen = {s}  # visited cells
    while q:  # until queue is empty
        (r, c), d = q.popleft()  # take front cell
        if (r, c) == e: return d  # at end: return steps
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):  # down, up, right, left
            nr, nc = r + dr, c + dc  # neighbour cell
            if (0 <= nr < R and 0 <= nc < C  # inside the grid?
                    and g[nr][nc] == 0  # not a wall?
                    and (nr, nc) not in seen):  # not visited?
                seen.add((nr, nc))  # mark visited
                q.append(((nr, nc), d + 1))  # enqueue with steps + 1
    return -1  # no route
maze = [[0,0,1],[1,0,1],[0,0,0]]  # 0 open, 1 wall
print(maze_bfs(maze, (0,0), (2,2)))  # 4

# ======================================================================
# BFS PROBLEM 2 | QUESTION: On Facebook, list every person within K
#   friend-levels of "You", with their level (level 1 = direct friend).
#   Hint: BFS with a level counter, stop at depth K.
# ======================================================================
from collections import deque  # queue for BFS
def within_k(friends, me, k):  # people within k levels
    q = deque([(me, 0)])  # (person, level)
    seen = {me}  # visited people
    out = []  # answer list
    while q:  # until queue is empty
        p, d = q.popleft()  # take front person
        if d == k: continue  # level k: do not go deeper
        for f in friends[p]:  # each friend of p
            if f not in seen:  # not met before
                seen.add(f)  # mark when ENQUEUED
                out.append((f, d + 1))  # save friend + level
                q.append((f, d + 1))  # explore later
    return out  # final list
fr = {'You': ['Rahim', 'Karim'],  # friend lists
      'Rahim': ['You', 'Hasan'],  # Rahim knows You, Hasan
      'Karim': ['You', 'Nadia'],  # Karim knows You, Nadia
      'Hasan': ['Rahim'], 'Nadia': ['Karim']}  # last two people
print(within_k(fr, 'You', 2))  # [('Rahim',1), ('Karim',1), ('Hasan',2), ('Nadia',2)]

# ======================================================================
# BFS PROBLEM 3 | QUESTION: How many separate friend-groups (connected
#   components) are there? Print the members of each group.
#   Hint: start a new BFS from every node not yet visited.
# ======================================================================
from collections import deque  # queue for BFS
def components(g):  # g = graph dictionary
    seen = set()  # visited nodes
    groups = []  # answer: list of groups
    for s in g:  # try every node as a start
        if s in seen:  # already in a group?
            continue  # skip it
        q = deque([s])  # new BFS from s
        seen.add(s)  # mark s visited
        comp = []  # nodes of this group
        while q:  # until queue is empty
            u = q.popleft()  # take front node
            comp.append(u)  # add to this group
            for v in g[u]:  # each neighbour
                if v not in seen:  # not visited yet
                    seen.add(v)  # mark when ENQUEUED
                    q.append(v)  # explore later
        groups.append(comp)  # save the finished group
    return groups  # all groups
g3 = {'A': ['B'], 'B': ['A'], 'C': ['D'], 'D': ['C'], 'E': []}  # 3 separate groups
print(components(g3))  # [['A','B'], ['C','D'], ['E']]

# ======================================================================
# BFS PROBLEM 4 | QUESTION: Print the nodes of the graph LEVEL BY LEVEL
#   starting from A (level 0 = A, level 1 = its neighbours, ...).
#   Hint: BFS, process the queue one level (one batch) at a time.
# ======================================================================
from collections import deque  # queue for BFS
def levels(graph, start):  # nodes grouped by level
    seen = {start}  # visited nodes
    q = deque([start])  # queue starts with the start node
    out = []  # answer: list of levels
    while q:  # until queue is empty
        level = []  # nodes of the current level
        for _ in range(len(q)):  # exactly the nodes now in queue
            u = q.popleft()  # take front node
            level.append(u)  # add to current level
            for v in graph[u]:  # each neighbour
                if v not in seen:  # not visited yet
                    seen.add(v)  # mark visited
                    q.append(v)  # belongs to the NEXT level
        out.append(level)  # save this level
    return out  # all levels
graph = {'A': ['B', 'C'], 'B': ['A', 'D', 'E'],  # graph: node -> neighbours
         'C': ['A', 'F'], 'D': ['B'],  # C and D lists
         'E': ['B', 'F'], 'F': ['C', 'E']}  # E and F lists
print(levels(graph, 'A'))  # [['A'], ['B', 'C'], ['D', 'E', 'F']]

# ======================================================================
# BFS PROBLEM 5 | QUESTION: Can students be split into TWO teams so that
#   no two friends are in the same team? (Bipartite check)
#   Hint: BFS 2-colouring, a neighbour must get the opposite colour.
# ======================================================================
from collections import deque  # queue for BFS
def is_bipartite(g):  # True if 2 teams are possible
    color = {}  # node -> team 0 or 1
    for s in g:  # handle every separate group
        if s in color:  # already coloured?
            continue  # skip it
        color[s] = 0  # first node goes to team 0
        q = deque([s])  # BFS from s
        while q:  # until queue is empty
            u = q.popleft()  # take front node
            for v in g[u]:  # each neighbour
                if v not in color:  # not coloured yet
                    color[v] = 1 - color[u]  # opposite team
                    q.append(v)  # explore later
                elif color[v] == color[u]:  # friend in SAME team?
                    return False  # conflict: impossible
    return True  # no conflict found
square = {'A': ['B', 'D'], 'B': ['A', 'C'], 'C': ['B', 'D'], 'D': ['C', 'A']}  # 4-cycle
triangle = {'A': ['B', 'C'], 'B': ['A', 'C'], 'C': ['A', 'B']}  # 3-cycle
print(is_bipartite(square), is_bipartite(triangle))  # True False


# ######################################################################
# PART 2 : DFS  (Depth First Search)  stack, LIFO, go deep then backtrack
# ######################################################################

# ======================================================================
# CORE DFS | Find a path from A to F (not always the shortest)
# ======================================================================
def dfs(graph, start, goal):  # same inputs as BFS
    stack = [[start]]  # list used as a STACK of paths
    visited = set()  # explored nodes
    while stack:  # loop until stack is empty
        path = stack.pop()  # take LAST path (LIFO)
        node = path[-1]  # current node
        if node == goal:  # goal reached?
            return path  # yes: return this path
        if node not in visited:  # not explored yet?
            visited.add(node)  # mark explored
            for neighbor in reversed(graph[node]):  # reversed: 1st neighbour pops first
                if neighbor not in visited:  # only new nodes
                    stack.append(path + [neighbor])  # push on top
    return None  # no path found
graph = {'A': ['B', 'C'], 'B': ['A', 'D', 'E'],  # graph: node -> neighbours
         'C': ['A', 'F'], 'D': ['B'],  # C and D lists
         'E': ['B', 'F'], 'F': ['C', 'E']}  # E and F lists
print(dfs(graph, 'A', 'F'))  # ['A', 'B', 'E', 'F']

# ======================================================================
# DFS PROBLEM 1 | QUESTION: Does an undirected graph contain a CYCLE?
#   Hint: recursive DFS, a visited neighbour that is not my parent = cycle.
# ======================================================================
def has_cycle(g):  # True if graph has a cycle
    seen = set()  # visited nodes
    def dfs(u, parent):  # u = node, parent = who sent me
        seen.add(u)  # mark visited
        for v in g[u]:  # each neighbour
            if v not in seen:  # new node
                if dfs(v, u): return True  # cycle found deeper
            elif v != parent:  # visited and not my parent
                return True  # back-edge = cycle
        return False  # no cycle from here
    return any(dfs(u, None) for u in g if u not in seen)  # try every part
g1 = {'A': ['B', 'C'], 'B': ['A', 'D', 'E'],  # has cycle A-B-E-F-C
      'C': ['A', 'F'], 'D': ['B'],  # more edges
      'E': ['B', 'F'], 'F': ['C', 'E']}  # more edges
g2 = {'A': ['B'], 'B': ['A', 'C'], 'C': ['B']}  # a straight line
print(has_cycle(g1), has_cycle(g2))  # True False

# ======================================================================
# DFS PROBLEM 2 | QUESTION: A map has land (1) and water (0).
#   Count the number of ISLANDS (groups of connected 1s).
#   Hint: DFS flood fill, sink each island once found.
# ======================================================================
def islands(g):  # count groups of 1s
    R, C = len(g), len(g[0])  # rows, columns
    cnt = 0  # island counter
    def dfs(r, c):  # sink one whole island
        if not (0 <= r < R and 0 <= c < C):  # outside the grid?
            return  # stop
        if g[r][c] != 1: return  # water or visited: stop
        g[r][c] = 2  # mark visited
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):  # 4 directions
            dfs(r + dr, c + dc)  # go deeper (recursion)
    for r in range(R):  # every row
        for c in range(C):  # every column
            if g[r][c] == 1:  # new unvisited land
                dfs(r, c)  # sink the whole island
                cnt += 1  # count it
    return cnt  # total islands
print(islands([[1,1,0],[0,0,1],[1,0,1]]))  # 3

# ======================================================================
# DFS PROBLEM 3 | QUESTION: Print ALL possible paths from A to F
#   (no node repeated in one path).   Hint: DFS + backtracking.
# ======================================================================
def all_paths(graph, node, goal, path=None):  # collect every path
    path = path or [node]  # first call: path starts here
    if node == goal:  # goal reached?
        return [path]  # this one path is an answer
    result = []  # all paths found from here
    for nb in graph[node]:  # each neighbour
        if nb not in path:  # avoid loops
            result += all_paths(graph, nb, goal, path + [nb])  # go deeper, collect
    return result  # everything found below
graph = {'A': ['B', 'C'], 'B': ['A', 'D', 'E'],  # graph: node -> neighbours
         'C': ['A', 'F'], 'D': ['B'],  # C and D lists
         'E': ['B', 'F'], 'F': ['C', 'E']}  # E and F lists
print(all_paths(graph, 'A', 'F'))  # [['A','B','E','F'], ['A','C','F']]

# ======================================================================
# DFS PROBLEM 4 | QUESTION: Print the folder structure of a computer,
#   a sub-folder indented 2 spaces more than its parent folder.
#   Hint: recursive DFS, pass the depth down.
# ======================================================================
folders = {"Computer": ["Documents", "Pictures", "Videos"],  # folder -> sub-folders
           "Documents": ["Study", "Projects"],  # Documents has two
           "Study": [], "Projects": [],  # empty folders
           "Pictures": ["Photos"], "Photos": [],  # Pictures has one
           "Videos": []}  # empty folder
def show(folder, depth=0):  # print one folder and its insides
    print("  " * depth + folder)  # indent by depth, then the name
    for sub in folders[folder]:  # each sub-folder
        show(sub, depth + 1)  # go deeper (one more indent)
show("Computer")  # start at the top folder

# ======================================================================
# DFS PROBLEM 5 | QUESTION: Find ANY path from the start to the exit in a
#   maze (0 = open, 1 = wall) and print the cells of the path.
#   Hint: iterative DFS with a stack of (cell, path).
# ======================================================================
def maze_dfs(g, s, e):  # grid g, start s, exit e
    R, C = len(g), len(g[0])  # rows, columns
    stack = [(s, [s])]  # stack of (cell, path so far)
    seen = {s}  # visited cells
    while stack:  # until stack is empty
        (r, c), path = stack.pop()  # take LAST pushed (LIFO)
        if (r, c) == e:  # reached the exit?
            return path  # yes: return the path
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):  # 4 directions
            nr, nc = r + dr, c + dc  # neighbour cell
            if (0 <= nr < R and 0 <= nc < C  # inside the grid?
                    and g[nr][nc] == 0  # not a wall?
                    and (nr, nc) not in seen):  # not visited?
                seen.add((nr, nc))  # mark visited
                stack.append(((nr, nc), path + [(nr, nc)]))  # push cell + longer path
    return None  # no route
maze = [[0,0,1],[1,0,1],[0,0,0]]  # 0 open, 1 wall
print(maze_dfs(maze, (0,0), (2,2)))  # [(0,0),(0,1),(1,1),(2,1),(2,2)]


# ######################################################################
# PART 3 : A*  (A-Star)  priority queue, f = g + h, least-cost path
# ######################################################################

# ======================================================================
# CORE A* | Find the least-cost path from A to F
#   g = real cost so far, h = guessed cost to goal, f = g + h
# ======================================================================
import heapq  # heapq = priority queue, smallest first
def astar(graph, start, goal, h):  # h = heuristic dict
    pq = [(h[start], 0, start, [start])]  # entry = (f, g, node, path)
    visited = set()  # finished nodes
    while pq:  # loop until queue is empty
        f, g, node, path = heapq.heappop(pq)  # pop SMALLEST f
        if node == goal:  # goal popped = best path
            return path, g  # path + total cost
        if node in visited:  # old duplicate entry?
            continue  # skip it
        visited.add(node)  # mark finished
        for nb, cost in graph[node]:  # neighbour + road cost
            if nb not in visited:  # only unfinished nodes
                new_g = g + cost  # real cost so far
                new_f = new_g + h[nb]  # f = g + h
                heapq.heappush(pq, (new_f, new_g,  # push with priority f
                               nb, path + [nb]))  # rest of the entry
    return None, float('inf')  # no path, cost infinite
wg = {'A': [('B', 1), ('C', 4)],  # weighted graph: (neighbour, cost)
      'B': [('D', 2), ('E', 5)],  # B roads
      'C': [('F', 3)], 'D': [('F', 4)],  # C and D roads
      'E': [('F', 1)], 'F': []}  # E road, F = goal
h = {'A': 6, 'B': 5, 'C': 3, 'D': 4, 'E': 1, 'F': 0}  # guess: distance to F
print(astar(wg, 'A', 'F', h))  # (['A','B','D','F'], 7)

# ======================================================================
# A* PROBLEM 1 | QUESTION: Find the best route and total distance from
#   Home to Airport (distances in km, heuristic = straight-line guess).
# ======================================================================
import heapq  # priority queue
places = {"Home": [("Market", 2), ("School", 5)],  # road: (place, km)
          "Market": [("Hospital", 3)],  # Market -> Hospital
          "School": [("Hospital", 2)],  # School -> Hospital
          "Hospital": [("Airport", 4)],  # Hospital -> Airport
          "Airport": []}  # goal has no road out
heur = {"Home": 7, "Market": 5, "School": 4, "Hospital": 3, "Airport": 0}  # guess km to Airport
def route(start, goal):  # best route search
    pq = [(heur[start], 0, start, [start])]  # entry = (f, km so far, place, path)
    visited = set()  # finished places
    while pq:  # until queue is empty
        f, km, cur, path = heapq.heappop(pq)  # pop smallest f
        if cur == goal:  # reached the goal?
            print("Best Route:", path)  # print the route
            print("Total Distance:", km, "km")  # print the distance
            return  # done
        if cur in visited:  # old duplicate entry?
            continue  # skip it
        visited.add(cur)  # mark finished
        for nxt, d in places[cur]:  # each road from here
            if nxt not in visited:  # only unfinished places
                g2 = km + d  # km so far to next place
                heapq.heappush(pq, (g2 + heur[nxt], g2, nxt, path + [nxt]))  # f = g + h
    print("Route not found")  # queue empty: no route
route("Home", "Airport")  # Best Route: Home-Market-Hospital-Airport, 9 km

# ======================================================================
# A* PROBLEM 2 | QUESTION: A grid has walls (1). Find the MINIMUM steps
#   from top-left to bottom-right using A* with the MANHATTAN distance
#   heuristic. Print -1 if impossible.
# ======================================================================
import heapq  # priority queue
def astar_grid(g, s, e):  # grid, start, end
    R, C = len(g), len(g[0])  # rows, columns
    h = lambda p: abs(p[0]-e[0]) + abs(p[1]-e[1])  # Manhattan distance to end
    pq = [(h(s), 0, s)]  # entry = (f, g, cell)
    best = {s: 0}  # cheapest g found per cell
    while pq:  # until queue is empty
        f, d, (r, c) = heapq.heappop(pq)  # pop smallest f
        if (r, c) == e: return d  # reached end: steps
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):  # 4 directions
            n = (r + dr, c + dc)  # neighbour cell
            if (0 <= n[0] < R and 0 <= n[1] < C  # inside grid?
                    and g[n[0]][n[1]] == 0  # not a wall?
                    and d + 1 < best.get(n, 10**9)):  # cheaper than before?
                best[n] = d + 1  # remember new best g
                heapq.heappush(pq, (d+1 + h(n), d+1, n))  # push with f = g + h
    return -1  # no route
grid = [[0,0,0,0],[1,1,0,1],[0,0,0,0],[0,1,1,0]]  # 0 open, 1 wall
print(astar_grid(grid, (0,0), (3,3)))  # 6

# ======================================================================
# A* PROBLEM 3 | QUESTION: In the grid above, print the ACTUAL PATH (list
#   of cells) found by A*, not only the number of steps.
#   Hint: remember each cell's parent, walk back from the end.
# ======================================================================
import heapq  # priority queue
def astar_path(g, s, e):  # returns the list of cells
    R, C = len(g), len(g[0])  # rows, columns
    h = lambda p: abs(p[0]-e[0]) + abs(p[1]-e[1])  # Manhattan distance to end
    pq = [(h(s), 0, s)]  # entry = (f, g, cell)
    best = {s: 0}  # cheapest g per cell
    parent = {s: None}  # who we came from
    while pq:  # until queue is empty
        f, d, cur = heapq.heappop(pq)  # pop smallest f
        if cur == e:  # reached the end?
            path = []  # build the path backwards
            while cur is not None:  # until we pass the start
                path.append(cur)  # add this cell
                cur = parent[cur]  # step back to its parent
            return path[::-1]  # reverse: start -> end
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):  # 4 directions
            n = (cur[0] + dr, cur[1] + dc)  # neighbour cell
            if (0 <= n[0] < R and 0 <= n[1] < C  # inside grid?
                    and g[n[0]][n[1]] == 0  # not a wall?
                    and d + 1 < best.get(n, 10**9)):  # cheaper than before?
                best[n] = d + 1  # remember new best g
                parent[n] = cur  # remember where we came from
                heapq.heappush(pq, (d+1 + h(n), d+1, n))  # push with f = g + h
    return None  # no route
grid = [[0,0,0,0],[1,1,0,1],[0,0,0,0],[0,1,1,0]]  # 0 open, 1 wall
print(astar_path(grid, (0,0), (3,3)))  # [(0,0),(0,1),(0,2),(1,2),(2,2),(2,3),(3,3)]

# ======================================================================
# A* PROBLEM 4 | QUESTION (trace table): In which ORDER does A* expand the
#   nodes? Print (node, f, g) for each expanded node.
#   Hint: record a node when it is popped for the first time.
# ======================================================================
import heapq  # priority queue
def astar_trace(graph, start, goal, h):  # returns path, cost, order
    pq = [(h[start], 0, start, [start])]  # entry = (f, g, node, path)
    visited = set()  # finished nodes
    order = []  # expansion order for the trace table
    while pq:  # until queue is empty
        f, g, node, path = heapq.heappop(pq)  # pop SMALLEST f
        if node in visited:  # old duplicate entry?
            continue  # skip it
        visited.add(node)  # mark finished
        order.append((node, f, g))  # write one row of the trace table
        if node == goal:  # goal expanded?
            return path, g, order  # path + cost + trace table
        for nb, cost in graph[node]:  # neighbour + road cost
            if nb not in visited:  # only unfinished nodes
                heapq.heappush(pq, (g + cost + h[nb], g + cost, nb, path + [nb]))  # f = g + h
    return None, float('inf'), order  # no path
wg = {'A': [('B', 1), ('C', 4)],  # weighted graph: (neighbour, cost)
      'B': [('D', 2), ('E', 5)],  # B roads
      'C': [('F', 3)], 'D': [('F', 4)],  # C and D roads
      'E': [('F', 1)], 'F': []}  # E road, F = goal
h = {'A': 6, 'B': 5, 'C': 3, 'D': 4, 'E': 1, 'F': 0}  # guess: distance to F
path, cost, order = astar_trace(wg, 'A', 'F', h)  # run the search
print(order)  # [('A',6,0),('B',6,1),('D',7,3),('C',7,4),('E',7,6),('F',7,7)]
print(path, cost)  # ['A','B','D','F'] 7

# ======================================================================
# A* PROBLEM 5 | QUESTION: Solve the 8-PUZZLE with A* (heuristic = number
#   of misplaced tiles). Print the minimum number of moves.
#   State = 9-char string, '0' is the blank. Hint: blank swaps with a tile.
# ======================================================================
import heapq  # priority queue
def puzzle(start, goal):  # states are 9-char strings
    h = lambda s: sum(1 for i in range(9)  # count tiles...
                      if s[i] != '0' and s[i] != goal[i])  # ...not in goal place
    pq = [(h(start), 0, start)]  # entry = (f, g, state)
    seen = {start: 0}  # cheapest g per state
    while pq:  # until queue is empty
        f, g, s = heapq.heappop(pq)  # pop smallest f
        if s == goal:  # solved?
            return g  # g = minimum moves
        i = s.index('0')  # position of the blank
        r, c = divmod(i, 3)  # blank row, column
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):  # blank moves 4 ways
            nr, nc = r + dr, c + dc  # new blank row, column
            if 0 <= nr < 3 and 0 <= nc < 3:  # still inside 3x3?
                j = nr * 3 + nc  # new blank index
                t = list(s)  # copy state as list
                t[i], t[j] = t[j], t[i]  # swap blank with tile
                t = ''.join(t)  # back to string
                if g + 1 < seen.get(t, 99):  # cheaper than before?
                    seen[t] = g + 1  # remember new best g
                    heapq.heappush(pq, (g + 1 + h(t), g + 1, t))  # f = g + h
    return -1  # unsolvable
print(puzzle('283164705', '123804765'))  # 5 (minimum moves)

import heapq  # priority queue
def puzzle(start, goal):  # states are 9-char strings
    h = lambda s: sum(1 for i in range(9)  # count tiles...
                      if s[i] != '0' and s[i] != goal[i])  # ...not in goal place
    pq = [(h(start), 0, start)]  # entry = (f, g, state)
    seen = {start: 0}  # cheapest g per state
    while pq:  # until queue is empty
        f, g, s = heapq.heappop(pq)  # pop smallest f
        if s == goal:  # solved?
            return g  # g = minimum moves
        i = s.index('0')  # position of the blank
        r, c = divmod(i, 3)  # blank row, column
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):  # blank moves 4 ways
            nr, nc = r + dr, c + dc  # new blank row, column
            if 0 <= nr < 3 and 0 <= nc < 3:  # still inside 3x3?
                j = nr * 3 + nc  # new blank index
                t = list(s)  # copy state as list
                t[i], t[j] = t[j], t[i]  # swap blank with tile
                t = ''.join(t)  # back to string
                if g + 1 < seen.get(t, 99):  # cheaper than before?
                    seen[t] = g + 1  # remember new best g
                    heapq.heappush(pq, (g + 1 + h(t), g + 1, t))  # f = g + h
    return -1  # unsolvable
print(puzzle('283164705', '123804765'))  # 5 (minimum moves)

