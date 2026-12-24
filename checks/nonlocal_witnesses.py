"""Ideal strategy checks for Figures 4F, 17–19 and Table C1. No device calls.
Basis order is binary. Operations use only Gaussian integers before normalization.
"""

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

from itertools import product


def apply(word, k):
    phase = 1
    for j, symbol in enumerate(reversed(word)):
        mask = 1 << j
        if symbol in "ZY" and k & mask:
            phase *= -1
        if symbol == "Y":
            phase *= 1j
        if symbol in "XY":
            k ^= mask
    return k, phase


def compose(words, k):
    coeff = 1
    for word in reversed(words):
        k, p = apply(word, k)
        coeff *= p
    return k, coeff


grid = [["ZI", "IZ", "ZZ"], ["IX", "XI", "XX"], ["ZX", "XZ", "YY"]]
for line, sign in zip(grid + list(zip(*grid)), [1, 1, 1, 1, 1, -1], strict=True):
    for k in range(4):
        assert compose(line, k) == (k, sign)
        for u, v in product(line, repeat=2):
            assert compose([u, v], k) == compose([v, u], k)
# Two Bell pairs reordered by party give sum_k |k,k>/2.
for row in grid:
    for op in row:
        # Each displayed operator is real, so the same operator works for Bob.
        assert {(j, j, p**2) for k in range(4) for j, p in [apply(op, k)]} == {
            (k, k, 1) for k in range(4)
        }
for op, s in [("XXX", 1), ("XYY", -1), ("YXY", -1), ("YYX", -1)]:
    assert {apply(op, k) for k in (0, 7)} == {(0, s), (7, s)}
# CHSH completion by the reviewer. A=Z,X and B=(Z±X)/sqrt(2).
# Compute the numerator of each correlator on unnormalized |00>+|11>.
for x, y in product((0, 1), repeat=2):
    total = 0
    for b, w in [("Z", 1), ("X", (-1) ** y)]:
        for k in (0, 3):
            j, p = apply("ZX"[x] + b, k)
            if j in (0, 3):
                total += p * w
    assert total == 2 * (-1) ** (x * y)
# Divide by 2 sqrt(2), so S=4/sqrt(2) and win probability=(2+sqrt(2))/4.
print("All 9 intersections, 6 lines, 4 GHZ signs and 4 CHSH correlators passed.")
