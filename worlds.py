"""Run: python worlds.py arrays | hashing | strings | recursion | sorting"""
import sys, random, math
from collections import Counter
from random import randint as R, choice
import game
from levels import L, case

def word(n=8, abc="abcd"): return "".join(choice(abc) for _ in range(n))
def arr(): return [R(1, 40) for _ in range(2000)]
def maybe_sorted():
    a = arr(); return (sorted(a) if R(0, 1) else a,)
def by_count(a):
    c = Counter(a); return c, sorted(c, key=lambda x: (-c[x], x))
def second(a):
    c, _ = by_count(a); f = sorted(set(c.values()))
    return min(x for x in c if c[x] == f[-2]) if len(f) > 1 else -1
def maybe():
    a = nums(R(1, 100)); return (sorted(a) if R(0, 1) else a,)
def fib(n):
    a, b = 0, 1
    for _ in range(n): a, b = b, a + b
    return a
def small(): return [R(1, 30) for _ in range(R(20, 200))]
def rev2(s, k): return "".join(s[i:i+k][::-1] + s[i+k:i+2*k] for i in range(0, len(s), 2*k))
def iso(s, t): return len(set(s)) == len(set(t)) == len(set(zip(s, t)))
def pal(): h = word(R(1, 6), "ab"); return (h + h[::-1] if R(0, 1) else word(),)
def iso_args(): s = word(5); return (s, s.translate(str.maketrans("abcd", "wxyz")) if R(0, 1) else word(5, "xy"))
def rot():
    s = word(6); i = R(0, 5); return (s, s[i:] + s[:i] if R(0, 1) else word(6))
def ana():
    s = word(); return (s, "".join(random.sample(s, len(s))) if R(0, 1) else word())
def prefix():
    p = word(R(0, 4)); return ([p + word(R(0, 4)) for _ in range(R(2, 5))],)
def lcp(w):
    out = ""
    for c in zip(*w):
        if len(set(c)) > 1: break
        out += c[0]
    return out

def P(fn, title, sig, story, hint, gen, ans, example, budget=30000):
    game.EXAMPLES[fn] = (example, ans(*example))
    return title, L(fn, sig, story, hint, case(gen, ans), budget)

WORLDS = {
 "arrays": ("Visit items by index or with a for loop.", [
  P("arr_sum", "Array sum", "a", "Return the sum of a.", "Keep a running total.", lambda: (arr(),), sum, ([1, 2, 3],)),
  P("count_odd", "Count odds", "a", "How many numbers in a are odd?", "x % 2 == 1", lambda: (arr(),), lambda a: sum(x % 2 for x in a), ([1, 2, 3],)),
  P("is_sorted", "Sorted check", "a", "True if a never decreases.", "Compare neighbours.", maybe_sorted, lambda a: a == sorted(a), ([1, 3, 2],)),
  P("rev_array", "Mirror Knight", "a", "Return a reversed copy of a.", "Walk from the end.", lambda: (arr(),), lambda a: a[::-1], ([1, 2, 3],)),
 ]),
 "hashing": ("Count with a dict: d[x] = d.get(x, 0) + 1", [
  P("top_element", "Most frequent", "a", "Most frequent element; on a tie, the smallest.", "Count first, then compare.", lambda: (small(),), lambda a: by_count(a)[1][0], ([4, 2, 2, 4, 1],)),
  P("second_element", "Runner-up", "a", "Element with the second highest frequency (tie: smallest), or -1.", "Find the second largest count.", lambda: (small(),), second, ([1, 1, 1, 2, 2, 3],)),
  P("freq_sum", "High and low", "a", "Highest frequency plus lowest frequency.", "max and min of the counts.", lambda: (small(),), lambda a: max(Counter(a).values()) + min(Counter(a).values()), ([1, 1, 1, 2],)),
  P("uniques", "Lone Wolf", "a", "Sorted list of values appearing exactly once.", "Count, then filter.", lambda: (small(),), lambda a: sorted(x for x, n in Counter(a).items() if n == 1), ([3, 1, 3, 2],)),
 ]),
 "strings": ("Strings can be indexed and sliced, but not changed. Build new ones.", [
  P("reverse_k", "Reverse String II", "s, k", "In each block of 2k characters, reverse the first k.", "range(0, len(s), 2*k)", lambda: (word(R(1, 30)), R(1, 5)), rev2, ("abcdefg", 2)),
  P("is_pal", "Palindrome check", "s", "True if s reads the same backwards.", "Compare both ends.", pal, lambda s: s == s[::-1], ("abba",)),
  P("largest_odd", "Largest odd number", "s", "s is digits. Return the largest-valued odd substring, or ''.", "Cut after the last odd digit.", lambda: (word(8, "012345678"),), lambda s: s.rstrip("02468"), ("3542",)),
  P("common_prefix", "Common prefix", "words", "Longest prefix shared by all words.", "Compare one position at a time.", prefix, lcp, (["flow", "flag"],)),
  P("isomorphic", "Isomorphic", "s, t", "True if letters of s map one-to-one onto t (same length).", "Track the mapping both ways.", iso_args, iso, ("egg", "add")),
  P("rotate", "Rotate string", "s, goal", "True if rotating s can give goal (same length).", "Look for goal inside s + s.", rot, lambda s, g: g in s + s, ("abcde", "cdeab")),
  P("anagram", "Anagram", "s, t", "True if t uses exactly the letters of s.", "Compare letter counts.", ana, lambda s, t: Counter(s) == Counter(t), ("listen", "silent")),
  P("freq_sort", "Frequency Phoenix", "s", "Sort characters by frequency, high first (ties: alphabetical).", "Count, then sort by (-count, letter).", lambda: (word(20),), lambda s: "".join(c * s.count(c) for c in by_count(s)[1]), ("tree",)),
 ]),
}

def nums(n): return [R(-999, 999) for _ in range(n)]
def rec(*a, budget=20000):
    title, level = P(*a, budget)
    level["recursive"] = True
    return title, level
def srt(fn, title, hint, n, budget, recursive=False):
    title, level = P(fn, title, "a", f"Return a sorted copy of a using {title.lower()}.", hint, lambda: (nums(n),), sorted, ([5, 2, 4, 1],), budget)
    level.update(no_sort=True, recursive=recursive)
    return title, level

WORLDS["recursion"] = ("A base case stops; a recursive case calls itself on a smaller input.", [
 rec("sum_n", "Sum of first N", "n", "Return 1+2+...+n.", "n + sum_n(n-1)", lambda: (R(0, 400),), lambda n: n*(n+1)//2, (4,)),
 rec("rec_fact", "Factorial", "n", "Return n! (0! is 1).", "n * rec_fact(n-1)", lambda: (R(0, 30),), math.factorial, (4,)),
 rec("rec_sum", "Array sum", "a", "Return the sum of a.", "a[0] + rec_sum(a[1:])", lambda: (nums(R(0, 200)),), sum, ([1, 2, 3],)),
 rec("rec_reverse", "Reverse a string", "s", "Return s reversed.", "Reverse the rest, then add the first letter.", lambda: (word(R(0, 50)),), lambda s: s[::-1], ("abc",)),
 rec("rec_pal", "Palindrome", "s", "True if s is a palindrome.", "Compare the ends, recurse on the middle.", pal, lambda s: s == s[::-1], ("abba",)),
 rec("rec_prime", "Prime check", "n", "True if n is prime.", "Use a helper that tries divisor d, then d+1.", lambda: (R(1, 5000),), lambda n: n > 1 and all(n % d for d in range(2, math.isqrt(n)+1)), (7,)),
 rec("rec_rev_array", "Reverse an array", "a", "Return a reversed copy of a.", "Last item + reverse of the rest.", lambda: (nums(R(0, 200)),), lambda a: a[::-1], ([1, 2, 3],)),
 rec("rec_sorted", "Sorted check", "a", "True if a never decreases.", "Check one pair, recurse on the rest.", maybe, lambda a: a == sorted(a), ([1, 3, 2],)),
 rec("digit_sum", "Digit sum", "n", "Return the sum of the digits of n.", "n % 10 + digit_sum(n // 10)", lambda: (R(0, 10**12),), lambda n: sum(map(int, str(n))), (472,)),
 rec("fib", "Fibonacci Lich", "n", "Return the nth Fibonacci number (fib(0)=0, fib(1)=1).", "fib(n-1) + fib(n-2)", lambda: (R(0, 22),), fib, (6,), budget=500000),
])
WORLDS["sorting"] = ("Selection, bubble, insertion: O(n^2). Merge and quick: about O(n log n).", [
 srt("selection", "Selection sort", "Pick the smallest remaining item each time.", 150, 200000),
 srt("bubble", "Bubble sort", "Swap neighbours that are out of order.", 150, 200000),
 srt("insertion", "Insertion sort", "Slide each item left into place.", 150, 200000),
 srt("merge", "Merge sort", "Sort both halves, then merge them.", 2000, 300000, True),
 srt("quick", "Quick sort", "Split around a random pivot.", 2000, 300000, True),
 srt("rec_bubble", "Recursive bubble sort", "One pass, then recurse on the first n-1.", 150, 200000, True),
 srt("rec_insertion", "Recursive insertion sort", "Sort the first n-1, then insert the last.", 150, 200000, True),
 srt("final_sort", "Sorting Titan", "Use any fast sort you have written.", 3000, 500000),
])

def load(world):
    lesson, p = WORLDS[world]
    game.RANKS = []
    for k in range(0, len(p), 2):
        key = f"{world.title()} {k//2+1}"
        game.LESSONS[key] = lesson
        game.RANKS.append((key, p[k][0], p[k][1], p[k+1][0], p[k+1][1]))
    game.SAVE = game.HERE / f"save_{world}.json"

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in WORLDS:
        sys.exit("Choose a world: python worlds.py " + " | ".join(WORLDS))
    load(sys.argv[1])
    try: game.main()
    except (KeyboardInterrupt, EOFError): print("\nProgress saved. Farewell!")
