from levels import Chests as C

LESSONS = {
 "F": "Running value: visit each item once and remember what you need.\nSum of [2, 5, 1] goes 0 -> 2 -> 7 -> 8. Time: O(n).",
 "E": "Stack: last in, first out. In Python use a list: s.append(x), s.pop().\nPush 1, 2, 3 and you pop 3, 2, 1.",
 "D": "Dict: find a value by its key in one step.\nd[x] = d.get(x, 0) + 1 counts x. `key in d` checks for a key.",
 "C": "Binary search: in a sorted list, look at the middle and drop the half\nthat cannot hold the key. Finding 7 in [1,3,5,7,9]: see 5, go right.",
 "B": "Sort first, then neighbours sit together. sorted(v) sorts tuples by\ntheir first value. Two pointers walk two sorted lists side by side.",
 "A": "BFS: explore nearest places first using a queue (collections.deque).\nTake one out, add its unseen neighbours, repeat.",
 "S": "Dynamic programming: solve small cases, save them, build bigger ones.\nStairs: ways(n) = ways(n-1) + ways(n-2).",
}

# fn: (arguments, expected)
EXAMPLES = {
 "trial_f": (([2, 5, 1],), 8),
 "boss_f": (([4, 9, 9, 7],), 7),
 "trial_e": (([1, 2, 3],), [3, 2, 1]),
 "boss_e": (("([)]",), False),
 "trial_d": (([5, 2, 5],), {5: 2, 2: 1}),
 "boss_d": (([3, 8, 4], 7), [0, 2]),
 "trial_c": ((C([1, 3, 5, 7, 9]), 7), 3),
 "boss_c": ((C([1, 4, 4, 4, 9]), 4), 1),
 "trial_b": (([1, 6], [2, 3]), [1, 2, 3, 6]),
 "boss_b": (([(5, 7), (1, 3), (2, 4)],), [(1, 4), (5, 7)]),
 "trial_a": (({0: [1], 1: [0], 2: []}, 0), 2),
 "boss_a": ((["..", "#."],), 2),
 "trial_s": ((3,), 3),
 "boss_s": (([2, 5], 9), 3),
}
