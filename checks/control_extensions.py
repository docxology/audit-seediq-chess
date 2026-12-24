"""Exact independent scope checks for Game Over v1.0. Run with assertions enabled."""

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

from itertools import permutations, product
from fractions import Fraction as F

# Fig. 28. Enumerate every bijection and every potential blocking pair.
left = ["xyz", "yxz", "xyz"]
right = ["BAC", "ABC", "ABC"]
stable = []
for perm in permutations("xyz"):
    blocks = [
        (i, j)
        for i, j in product(range(3), repeat=2)
        if left[i].index("xyz"[j]) < left[i].index(perm[i])
        and right[j].index("ABC"[i]) < right[j].index("ABC"[perm.index("xyz"[j])])
    ]
    if not blocks:
        stable.append("".join(perm))
assert stable == ["xyz", "yxz"]
print("Stable in A,B,C order", stable)

# Fig. 29. Pairwise majority, plurality and Borda.
orders = ["ABC", "BCA", "CAB"]
for x, y in zip("ABC", "BCA"):
    assert sum(p.index(x) < p.index(y) for p in orders) == 2
    assert sum(p[0] == x for p in orders) == 1
    assert sum(2 - p.index(x) for p in orders) == 3

# pp. 47–48, 62. Scale cost of each competing job, holding preferences fixed.
slots = range(3)
profiles = list(product(slots, repeat=3))


def system(a):
    return sum(a.count(s) ** 2 + F(s, 5) * a.count(s) for s in slots)


def equilibrium(a, c):
    return all(
        c * (a.count(s) - 1) + F(s, 5) <= c * a.count(t) + F(t, 5)
        for s in a
        for t in slots
        if s != t
    )


efficient = {a for a in profiles if system(a) == F(18, 5)}
assert len(efficient) == 6 and min(map(system, profiles)) == F(18, 5)
for c in [0, F(39, 100), F(2, 5), F(41, 100), 1, 2]:
    eq = {a for a in profiles if equilibrium(a, c)}
    assert (eq == efficient) == (c > F(2, 5))
    if c == F(2, 5):
        assert (0, 0, 1) in eq and system((0, 0, 1)) == F(26, 5)
p = [F(23, 60), F(1, 3), F(17, 60)]
assert all(1 + 4 * p[s] + F(s, 5) == F(38, 15) for s in slots)
assert sum(system(a) * p[i] * p[j] * p[k] for a in profiles for i, j, k in [a]) == F(
    557, 100
)
assert F(263, 68) - F(155, 34) / 10 == F(232, 68) == F(121, 34) - F(5, 34)
print("Voting, charging and revenue recycling checks passed")
