import random
from collections import deque
R = random.randint

def nums(n, hi=10**6): return [R(-hi, hi) for _ in range(n)]

class Chests:
    """Sorted chests. Only len(c) and c[i] work, and every look costs 1."""
    def __init__(self, data, limit=40): self._d, self.left = data, limit
    def __len__(self): return len(self._d)
    def __getitem__(self, i):
        if i >= len(self._d): raise IndexError
        if self.left <= 0: raise RuntimeError("No torches left: too many chests opened")
        self.left -= 1
        return self._d[i]

def chest_case(first):
    d = sorted(R(0, 3000) for _ in range(5000)) if first else sorted(random.sample(range(10**6), 5000))
    t = random.choice(d + [-1])
    return (Chests(d), t), (d.index(t) if t in d else -1)

def brackets():
    s = ""
    for _ in range(300):
        a, b = random.choice(["()", "[]", "{}"])
        s = random.choice([a + s + b, s + a + b])
    ok = random.random() < .5
    if not ok: s = random.choice([s[1:], s + "(", "([)]" + s])
    return (s,), ok

def two_sum():
    a = random.sample(range(1, 10**6, 2), 3000)
    i, j = sorted(random.sample(range(3000), 2))
    return (a, a[i] + a[j]), lambda r: len(r) == 2 and r[0] != r[1] and a[r[0]] + a[r[1]] == a[i] + a[j]

def intervals():
    v = [(s, s + R(0, 30)) for s in (R(0, 20000) for _ in range(1000))]
    out = []
    for s, e in sorted(v):
        if out and s <= out[-1][1]: out[-1] = (out[-1][0], max(e, out[-1][1]))
        else: out.append((s, e))
    return (v,), out

def maze():
    g = ["".join("#" if random.random() < .2 else "." for _ in range(30)) for _ in range(30)]
    g[0] = "." + g[0][1:]; g[-1] = g[-1][:-1] + "."
    q, seen = deque([(0, 0, 0)]), {(0, 0)}
    best = -1
    while q:
        r, c, d = q.popleft()
        if (r, c) == (29, 29): best = d; break
        for y, x in ((r+1, c), (r-1, c), (r, c+1), (r, c-1)):
            if 0 <= y < 30 and 0 <= x < 30 and g[y][x] == "." and (y, x) not in seen:
                seen.add((y, x)); q.append((y, x, d + 1))
    return (g,), best

def coins():
    c, amt = random.sample([2, 5, 7, 11, 13], 3), R(100, 500)
    best = [0] + [10**9] * amt
    for i in range(1, amt + 1):
        best[i] = min([best[i-x] + 1 for x in c if x <= i], default=10**9)
    return (c, amt), best[amt] if best[amt] < 10**9 else -1

def reach_stairs():
    n = R(30, 60); a, b = 1, 1
    for _ in range(n): a, b = b, a + b
    return (n,), a

def case(args_fn, ans): 
    def make():
        a = args_fn(); return a, ans(*a)
    return make

def merged():
    a, b = sorted(nums(500)), sorted(nums(500))
    return (a, b), sorted(a + b)

def friends():
    g = {i: [] for i in range(200)}
    for _ in range(150):
        a, b = R(0, 199), R(0, 199); g[a].append(b); g[b].append(a)
    seen, todo = {0}, [0]
    while todo:
        for n in g[todo.pop()]:
            if n not in seen: seen.add(n); todo.append(n)
    return (g, 0), len(seen)

def L(fn, sig, story, hint, make, budget): return dict(fn=fn, sig=sig, story=story, hint=hint, make=make, budget=budget)

# (rank, skill, trial, boss name, boss). Append tuples here to add ranks.
RANKS = [
 ("F", "Array Blade",
  L("trial_f", "a", "Return the sum of the list a.", "Keep a running total.", case(lambda: (nums(100),), sum), 2000),
  "Goblin Twins", L("boss_f", "a", "Return the second largest DISTINCT value in a.", "Track best and second in one pass.",
      case(lambda: (nums(2000, 500),), lambda a: sorted(set(a))[-2]), 30000)),
 ("E", "Stack Shield",
  L("trial_e", "a", "Return a reversed copy of a.", "Push all, then pop.", case(lambda: (nums(100),), lambda a: a[::-1]), 2000) | {"keep": True},
  "Bracket Golem", L("boss_e", "s", "Return True if the brackets in s are balanced, else False.", "Push openers; each closer must match the top.", brackets, 20000)),
 ("D", "Hash Lantern",
  L("trial_d", "a", "Return a dict of value -> how often it appears in a.", "d.get(x, 0) + 1", case(lambda: (nums(200, 5),), lambda a: {x: a.count(x) for x in a}), 3000),
  "Mimic Pair", L("boss_d", "a, target", "Return [i, j], two different indexes where a[i] + a[j] == target.", "Remember each value's index in a dict.", two_sum, 30000)),
 ("C", "Binary Bow",
  L("trial_c", "chests, key", "Return the index of key in sorted chests, or -1. Only 40 looks!", "Halve the search range each time.", lambda: chest_case(False), 2000),
  "Echo Hydra", L("boss_c", "chests, key", "Values repeat. Return the FIRST index of key, or -1. Only 40 looks!", "On a match, keep searching left.", lambda: chest_case(True), 2000)),
 ("B", "Sorting Spear",
  L("trial_b", "a, b", "Merge two sorted lists into one sorted list.", "Two pointers (sorted() also works).", merged, 10000),
  "Overlap Wraith", L("boss_b", "v", "Merge overlapping (start, end) tuples. Return a sorted list of tuples.", "Sort by start, extend the last one.", intervals, 30000)),
 ("A", "BFS Boots",
  L("trial_a", "graph, start", "Return how many nodes are reachable from start (include it).", "Visited set plus a to-do list.", friends, 10000),
  "Maze Minotaur", L("boss_a", "grid", "Fewest steps from top-left to bottom-right ('#' is a wall), or -1.", "Breadth-first search with collections.deque.", maze, 60000)),
 ("S", "Memory Crown",
  L("trial_s", "n", "Ways to climb n stairs taking 1 or 2 steps.", "Each answer is the sum of the previous two.", reach_stairs, 1000),
  "Coin Dragon", L("boss_s", "coins, amount", "Fewest coins that make amount, or -1.", "Build answers for 0..amount.", coins, 30000)),
]
