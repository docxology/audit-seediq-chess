"""Exact checks for pp. 19–20, 24–25, 53, 58 and 60–61. X maximizes outcome and delays a forced loss."""

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

from fractions import Fraction as F
from functools import lru_cache

a = tuple(map(F, (1, 2, "1/2", 3)))
b = tuple(map(F, (1, "1/2", 2, "1/5")))
d = F(10)
level = (d + sum(x / y for x, y in zip(a, b))) / sum(1 / y for y in b)
level_star = (2 * d + sum(x / y for x, y in zip(a, b))) / sum(1 / y for y in b)
ne = tuple((level - ai) / bi for ai, bi in zip(a, b))
star = tuple((level_star - ai) / (2 * bi) for ai, bi in zip(a, b))
latstar = tuple(ai + bi * fi for ai, bi, fi in zip(a, b, star))
toll = tuple(max(latstar) - li for li in latstar)
pigou = tuple(bi * fi for bi, fi in zip(b, star))


def dot(xs, ys):
    return sum(x * y for x, y in zip(xs, ys))


C = d * level
Cstar = dot(star, latstar)
T = dot(star, toll)
Tp = dot(star, pigou)
assert ne == tuple(map(F, ["87/34", "53/17", "26/17", "95/34"]))
assert star == tuple(map(F, ["127/68", "93/34", "18/17", "295/68"]))
assert toll == (1, F(1, 2), F(5, 4), 0)
assert (C, Cstar, T, Tp) == (F(605, 17), F(580, 17), F(155, 34), F(225, 17))
assert (Tp - T) / Tp == F(59, 90) and (C - Cstar) / C == F(5, 121)
print(
    f"Wardrop {ne}, optimum {star}, route latencies {latstar}; cost {C}, {Cstar}; perceived equilibrium costs {level}, {max(latstar)}, {level_star}; toll {toll}, transfers {T} vs {Tp}, drop {(Tp - T) / Tp}, PoA {C / Cstar}, drop {(C - Cstar) / C}"
)


def ttt(rows, cols, k, inspect=False):
    wins = []
    for r in range(rows):
        for c in range(cols):
            for dr, dc in ((0, 1), (1, 0), (1, 1), (1, -1)):
                if 0 <= r + dr * (k - 1) < rows and 0 <= c + dc * (k - 1) < cols:
                    wins.append(
                        sum(1 << (cols * (r + i * dr) + c + i * dc) for i in range(k))
                    )
    valid = (1 << (rows * cols)) - 1

    @lru_cache(None)
    def solve(a, b):
        if any(b & line == line for line in wins):
            return (-1, 0)
        rest = valid & ~(a | b)
        if not rest:
            return (0, 0)
        best = (-2, 0)
        while rest:
            p = rest & -rest
            value, depth = solve(b, a | p)
            value = -value
            depth += 1
            rank = (value, -depth if value >= 0 else depth)
            if rank > best:
                best = rank
            rest ^= p
        return best[0], abs(best[1])

    assert solve(0, 0) == {3: (0, 9), 4: (1, 7)}[cols]
    assert solve.cache_info().currsize == {3: 5478, 4: 111973}[cols]
    print("ttt", rows, cols, k, solve(0, 0), solve.cache_info())
    if inspect:
        moves = ("b2", "c2", "c3", "a1", "b3", "a3", "d3")
        x, y = 0, 0
        for move in moves:
            prev = solve(x, y)
            bit = 1 << ((int(move[1]) - 1) * cols + (ord(move[0]) - 97))
            x, y = y, x | bit
            assert solve(x, y) == (-prev[0], prev[1] - 1)
            if move == "b3":
                threats = [
                    i
                    for i in range(12)
                    if not ((x | y) >> i) & 1
                    and any(((y | (1 << i)) & line) == line for line in wins)
                ]
                assert threats == [1, 8, 11]
    solve.cache_clear()


ttt(3, 3, 3)
ttt(3, 4, 3, True)

# E3. For each own card, other-card order is ascending after removing own.

cards = range(3)
bet1, call1 = (F(1, 3), 0, 1), (0, F(2, 3), 1)
bet2, call2 = (F(1, 3), 0, 1), (0, F(1, 3), 1)


def posterior(weights):
    return tuple(F(w, sum(weights)) for w in weights)


half = F(1, 2)
third = F(1, 3)
expected = [
    [(half, -1, -1), (half, -third, -half), (half, F(7, 6), F(7, 6))],
    [(1, -1, -1), (1, 1, 1), (F(2, 5), 1, F(7, 5))],
    [(0, -1, -2), (F(1, 4), -1, -1), (1, -1, 2)],
    [(0, -1, -2), (F(1, 4), -1, -1), (1, -1, 2)],
]
for stage, policy in enumerate([bet1, bet2, call2, call1]):
    for i in cards:
        other = [j for j in cards if j != i]
        # At P1's final information set the own check probability cancels
        # at every positive tremble before taking the limit.
        weights = [
            [1, 1],
            [1 - bet1[j] for j in other],
            [bet1[j] for j in other],
            [bet2[j] for j in other],
        ][stage]
        belief = posterior(weights)
        a = b = F(0)
        for j, w in zip(other, belief):
            sign = 1 if i > j else -1
            if stage == 0:
                a += w * (
                    (1 - bet2[j]) * sign + bet2[j] * (-1 + call1[i] * (1 + 2 * sign))
                )
                b += w * (1 - call2[j] + 2 * sign * call2[j])
            elif stage == 1:
                a += w * sign
                b += w * (1 - call1[j] + 2 * sign * call1[j])
            else:
                a -= w
                b += 2 * w * sign
        assert (belief[0], a, b) == expected[stage][i]
        assert (1 - policy[i]) * a + policy[i] * b == max(a, b)
print("All 12 Kuhn posterior and payoff rows verified")

# E4. Solve three linear equations for the fixed policy. Verify printed decimals.
delta = F(19, 20)
acc = F(17, 20)


def safe(k):
    return F(17**k, 17**k + 3**k)


q = acc**2 + (1 - acc) ** 2
reset = (-1 - delta + delta**2 * q * (110 * safe(2) - 100)) / (
    1 - delta**2 * (1 - q + q * delta)
)
assert reset == F(4063900, 209789)
for k, (confidence, value) in enumerate(
    [
        ("0.500000000000000", "19.371368374890962"),
        ("0.850000000000000", "21.443545657779960"),
        ("0.969798657718121", "25.080652305139702"),
        ("0.994534412955466", "27.801585381247628"),
        ("0.999031123657329", "28.296223558452579"),
    ]
):
    v = (
        reset
        if k == 0
        else (reset + 1) / delta
        if k == 1
        else 110 * safe(k) - 100 + delta * reset
    )
    assert abs(v - F(value)) <= F(1, 2 * 10**15) and abs(safe(k) - F(confidence)) <= F(
        1, 2 * 10**15
    )
print("E4 displayed beliefs and values pass nearest-decimal tests")
