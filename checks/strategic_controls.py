"""Independent finite tests of Game Over v1.0, including explicitly altered assumptions."""

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

from fractions import Fraction as F
from itertools import permutations, product


# Fig. 24. Card order J Q K. P1 bets and calls. P2 calls and bets.
def kuhn():
    profile1 = ((F(1, 3), 0, 1), (0, F(2, 3), 1))
    profile2 = ((0, F(1, 3), 1), (F(1, 3), 0, 1))

    def payoff(p1, p2):
        a, b = p1
        c, d = p2
        v = F(0)
        for i, j in permutations(range(3), 2):
            s = 1 if i > j else -1
            v += a[i] * (1 - c[j] + c[j] * 2 * s) + (1 - a[i]) * (
                (1 - d[j]) * s + d[j] * (-1 + b[i] * (1 + 2 * s))
            )
        return v / 6

    policies = [
        (a, b) for a in product(range(2), repeat=3) for b in product(range(2), repeat=3)
    ]
    assert (
        payoff(profile1, profile2)
        == max(payoff(p, profile2) for p in policies)
        == min(payoff(profile1, p) for p in policies)
        == F(-1, 18)
    )


kuhn()


def locks(common, mode):
    # A program counter indexes a sequence of sets of held locks.
    def plan(a, b):
        held = [set(), {a}, {a, b}]
        if mode != "joint":
            held.append({b if mode == "fifo" else a})
        return held + [set()]

    tasks = [plan(0, 1), plan(0, 1) if common else plan(1, 0)]
    end = len(tasks[0]) - 1
    seen = {(0, 0)}
    stack = list(seen)
    dead = 0
    while stack:
        state = stack.pop()
        children = []
        for i in range(2):
            j = 1 - i
            if state[i] < end and not tasks[i][state[i] + 1] & tasks[j][state[j]]:
                children.append((state[0] + (i == 0), state[1] + (i == 1)))
        if not children and state != (end, end):
            dead += 1
        for child in children:
            if child not in seen:
                seen.add(child)
                stack.append(child)
    return len(seen), dead


for mode, expected in [("joint", (13, 12)), ("fifo", (17, 18)), ("lifo", (19, 16))]:
    assert [locks(c, mode) for c in range(2)] == [(expected[0], 1), (expected[1], 0)]

# One possible Chicken game. This is a countermodel, not a recovered matrix.
pay = [[F(16, 3), F(12, 3)], [F(17, 3), F(11, 3)]]
assert all(sum(row) / 2 == F(14, 3) for row in pay)
support = [(0, 0), (0, 1), (1, 0)]
for side in range(2):
    own = [(s[side], s[1 - side]) for s in support]
    assert sum(pay[i][j] for i, j in own) / 3 == 5
    for act in range(2):
        assert sum(pay[i][j] - pay[1 - i][j] for i, j in own if i == act) >= 0
assert pay[1][0] > pay[0][0] and (pay[1][0] + pay[0][1]) / 2 == F(29, 6) < 5


def charging(c, players):
    # Cost up to a constant. Check every support action against every deviation.
    for i, mix in enumerate(players):
        costs = [
            F(s, 5) + c * sum(other[s] for j, other in enumerate(players) if j != i)
            for s in range(3)
        ]
        assert sum(mix) == 1 and min(mix) >= 0
        assert all(not p or costs[s] == min(costs) for s, p in enumerate(mix))
    return sum(
        players[0][i]
        * players[1][j]
        * players[2][k]
        * sum(a.count(s) ** 2 + F(s, 5) * a.count(s) for s in range(3))
        for a in product(range(3), repeat=3)
        for i, j, k in [a]
    )


mix = (F(11, 20), F(9, 20), 0)
assert charging(F(2), [mix, mix, (0, 0, 1)]) == F(459, 100)
for c in map(F, ["1/2", "1", "2", "10"]):
    q = [F(1, 3) + (1 - i) / (10 * c) for i in range(3)]
    assert charging(c, [q] * 3) == F(557, 100) + F(3, 25) * (1 / c - F(1, 2)) ** 2

# Perfectly shared randomness only mixes deterministic profiles.
bits = list(product((0, 1), repeat=2))
assert (
    max(
        sum((a[x] ^ b[y]) == x * y for x, y in bits) for a, b in product(bits, repeat=2)
    )
    == 3
)
assert (
    max(
        sum((a[x] ^ b[y] ^ c[x ^ y]) == (x | y) for x, y in bits)
        for a, b, c in product(bits, repeat=3)
    )
    == 3
)
even = [(x, y, x ^ y) for x, y in bits]
odd = [(x, y, 1 ^ x ^ y) for x, y in bits]
assert (
    max(
        sum(r[x][y] == c[y][x] for x, y in product(range(3), repeat=2))
        for r in product(even, repeat=3)
        for c in product(even, even, odd)
    )
    == 8
)
print("Kuhn, locks, Chicken, charging and three local ceilings verified.")
# Fig. 18 also counts fixed global tables, a different search space.
tables = list(product((0, 1), repeat=9))
assert len(tables) == 512
assert not any(
    all(
        sum(t[3 * i : 3 * i + 3]) % 2 == 0 and sum(t[i::3]) % 2 == int(i == 2)
        for i in range(3)
    )
    for t in tables
)
