"""Independent exact checks of Game Over v1.0, pp. 21, 31 and Table E4."""

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

from fractions import Fraction
from math import gcd, lcm


def tiger_gaps(loss, listening_cost):
    """One-step policy-improvement gaps for listen at 0/1 and open at 2/3."""
    discount = Fraction(19, 20)
    accuracy = Fraction(17, 20)

    def safe_belief(count):
        odds = (accuracy / (1 - accuracy)) ** count
        return odds / (1 + odds)

    def agree_chance(count):
        safe = safe_belief(count)
        return accuracy * safe + (1 - accuracy) * (1 - safe)

    def opening_reward(count):
        safe = safe_belief(count)
        return 10 * safe - loss * (1 - safe)

    agree_once = agree_chance(1)
    reset_value = (
        -listening_cost * (1 + discount) + discount**2 * agree_once * opening_reward(2)
    ) / (1 - discount**2 * (1 - agree_once + discount * agree_once))

    def opening_value(count):
        return opening_reward(count) + discount * reset_value

    def candidate_value(count):
        if count == 0:
            return reset_value
        if count == 1:
            return (reset_value + listening_cost) / discount
        return opening_value(count)

    def listening_value(count):
        agree = agree_chance(count)
        return -listening_cost + discount * (
            agree * candidate_value(count + 1)
            + (1 - agree) * candidate_value(abs(count - 1))
        )

    return tuple(
        listening_value(count) - opening_value(count)
        if count < 2
        else opening_value(count) - listening_value(count)
        for count in range(4)
    )


def braess(toll):
    """Wardrop completion of p. 21 with the unit-demand affine diamond."""
    flow_shortcut = max(Fraction(0), 1 - 2 * toll)
    flow_outer = (1 - flow_shortcut) / 2
    cost_outer = 1 + flow_outer + flow_shortcut
    cost_shortcut = 2 * (flow_outer + flow_shortcut) + toll
    assert flow_outer == 0 or cost_outer <= cost_shortcut
    assert flow_shortcut == 0 or cost_shortcut <= cost_outer
    latency = Fraction(3, 2) + flow_shortcut**2 / 2
    return flow_outer, flow_shortcut, latency, toll * flow_shortcut


assert min(tiger_gaps(29, 1)) > 0
assert min(tiger_gaps(100, 21)) > 0
joint = tiger_gaps(29, 21)
assert joint[0] == -Fraction(808470, 209789)
assert joint[1] == -Fraction(39671197, 4195780)
print(
    "Tiger: joint change to loss 29 and listening cost 21 breaks the candidate policy",
    joint[:2],
)
print("Braess: (outer flow each, shortcut flow, travel cost, revenue)")
for charge in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(1)):
    print(charge, braess(charge))
assert braess(Fraction(0))[2] == 2
assert braess(Fraction(1, 2))[2] == Fraction(3, 2)

# Every gap is affine in loss and cost. Recover its exact zero line.

lines = []
for z, x, y in zip(tiger_gaps(0, 0), tiger_gaps(1, 0), tiger_gaps(0, 1)):
    terms = (x - z, y - z, z)
    scale = lcm(*(t.denominator for t in terms))
    ints = [int(t * scale) for t in terms]
    lines.append(tuple(i // gcd(*ints) for i in ints))
print("Require a*loss + b*cost + d >= 0 for each (a,b,d)", lines)
assert tiger_gaps(Fraction("28.856"), 1)[1] == -Fraction(27811, 524472500)
for loss in ("28.857", "122.917"):
    assert min(tiger_gaps(Fraction(loss), 1)) >= 0

# Issue 017. A feasible continuation outside the ladder, without a free reset.
# By left-right symmetry the equal-prior policy has the same return conditional
# on either hidden state. Ignoring a signal and running it therefore yields V.
V = Fraction(4063900, 209789)
p, a, gamma = Fraction(86, 100), Fraction(85, 100), Fraction(95, 100)
favorable = p * a + (1 - p) * (1 - a)
opening = 110 * p - 100 + gamma * V
listening = -1 + gamma * (
    p * a * 10 - (1 - p) * (1 - a) * 100 + favorable * gamma * V + (1 - favorable) * V
)
assert round(float(opening), 5) == 13.00280 and round(float(listening), 5) == 21.66035
assert tiger_gaps(29, 21)[0] == -Fraction(808470, 209789)
