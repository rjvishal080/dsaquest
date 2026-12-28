"""World: Basic Maths. Run: python maths.py"""
import random, math
from random import randint as R, choice
import game
from levels import L, case

def one(gen, ans): return case(lambda: (gen(),), ans)
def prime(n): return n > 1 and all(n % i for i in range(2, math.isqrt(n) + 1))
def big(): return R(0, 10**12)
def pal():
    h = str(R(1, 9999)); return int(h + h[::-1]) if R(0, 1) else R(0, 10**8)
def divisors(n):
    low = [i for i in range(1, math.isqrt(n) + 1) if n % i == 0]
    return sorted(set(low + [n // i for i in low]))
def pair():
    g = R(1, 10**4); return g * R(1, 10**5), g * R(1, 10**5)

# fn, title, args, story, hint, make, example args, expected, budget
P = [
 ("digits", "Count digits", "n", "How many digits does n (n >= 0) have?", "n // 10 drops the last digit. 0 has 1 digit.", one(big, lambda n: len(str(n))), (7052,), 4, 500),
 ("odd_digits", "Odd digits", "n", "How many digits of n are odd?", "n % 10 is the last digit.", one(big, lambda n: sum(int(c) % 2 for c in str(n))), (7052,), 2, 500),
 ("reverse", "Reverse a number", "n", "Return n with its digits reversed (120 -> 21).", "rev = rev * 10 + n % 10", one(big, lambda n: int(str(n)[::-1])), (120,), 21, 500),
 ("palindrome", "Palindrome number", "n", "True if n reads the same both ways.", "Reverse it and compare.", one(pal, lambda n: str(n) == str(n)[::-1]), (121,), True, 500),
 ("largest", "Largest digit", "n", "Return the largest digit of n.", "Keep the best digit seen.", one(big, lambda n: int(max(str(n)))), (2845,), 8, 500),
 ("factorial", "Factorial", "n", "Return 1*2*...*n (0 gives 1).", "Start at 1 and multiply.", one(lambda: R(0, 25), math.factorial), (4,), 24, 500),
 ("armstrong", "Armstrong number", "n", "True if the digits, each raised to the digit count, add up to n.", "Count the digits first.",
     one(lambda: choice([153, 370, 9474, 1634, R(10, 99999)]), lambda n: n == sum(int(c) ** len(str(n)) for c in str(n))), (153,), True, 500),
 ("perfect", "Perfect number", "n", "True if the divisors of n below n add up to n.", "Check pairs up to the square root.",
     one(lambda: choice([6, 28, 496, 8128, 33550336, R(2, 10**8)]), lambda n: n > 1 and sum(divisors(n)) == 2 * n), (28,), True, 40000),
 ("is_prime", "Prime check", "n", "True if n is prime.", "Only try divisors up to the square root.",
     one(lambda: choice([999999937, 1, 2, 961, R(2, 10**9)]), prime), (9,), False, 100000),
 ("count_primes", "Count primes to N", "n", "How many primes are <= n?", "Cross out multiples (a sieve).",
     one(lambda: R(1000, 5000), lambda n: sum(map(prime, range(n + 1)))), (10,), 4, 200000),
 ("gcd", "GCD", "a, b", "Largest number dividing both a and b.", "Replace (a, b) with (b, a % b).", case(pair, math.gcd), (12, 18), 6, 500),
 ("lcm", "LCM", "a, b", "Smallest number that both a and b divide.", "a * b // gcd(a, b)", case(pair, lambda a, b: a * b // math.gcd(a, b)), (4, 6), 12, 500),
 ("all_divisors", "Divisors", "n", "Return all divisors of n in ascending order.", "Each small divisor i has a partner n // i.", one(lambda: R(1, 10**8), divisors), (12,), [1, 2, 3, 4, 6, 12], 60000),
 ("prime_sum", "Number King", "n", "Final boss: return the sum of all primes <= n.", "Reuse your sieve.",
     one(lambda: R(1000, 5000), lambda n: sum(i for i in range(n + 1) if prime(i))), (10,), 17, 200000),
]

ranks = []
for k in range(0, len(P), 2):
    pairs = []
    for fn, title, sig, story, hint, make, ex, out, budget in P[k:k+2]:
        game.EXAMPLES[fn] = (ex, out)
        pairs.append((title, L(fn, sig, story, hint, make, budget)))
    key = f"M{k//2+1}"
    game.LESSONS[key] = "n % 10 gives the last digit; n // 10 removes it." if k < 8 else "Divisors come in pairs, so looking up to the square root is enough."
    ranks.append((key, pairs[0][0], pairs[0][1], pairs[1][0], pairs[1][1]))

game.RANKS = ranks
game.SAVE = game.HERE / "save_maths.json"

if __name__ == "__main__":
    try: game.main()
    except (KeyboardInterrupt, EOFError): print("\nProgress saved. Farewell!")
