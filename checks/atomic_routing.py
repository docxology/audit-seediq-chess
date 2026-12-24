"""Exact pure-equilibrium counterexample using ten indivisible route users."""

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

from fractions import Fraction
from itertools import product

DEMAND = 10
INTERCEPTS = (Fraction(1), Fraction(2), Fraction(1, 2), Fraction(3))
SLOPES = (Fraction(1), Fraction(1, 2), Fraction(2), Fraction(1, 5))
PAPER_TOLL = (Fraction(1), Fraction(1, 2), Fraction(5, 4), Fraction(0))


def latency(route, load):
    return INTERCEPTS[route] + SLOPES[route] * load


def total_latency(allocation):
    return sum(load * latency(route, load) for route, load in enumerate(allocation))


def is_equilibrium(allocation, toll):
    for origin, origin_load in enumerate(allocation):
        if origin_load == 0:
            continue
        current_cost = latency(origin, origin_load) + toll[origin]
        for destination, destination_load in enumerate(allocation):
            if destination == origin:
                continue
            changed_cost = (
                latency(destination, destination_load + 1) + toll[destination]
            )
            if changed_cost < current_cost:
                return False
    return True


def main():
    allocations = [
        loads for loads in product(range(DEMAND + 1), repeat=4) if sum(loads) == DEMAND
    ]
    assert len(allocations) == 286
    optimum = min(map(total_latency, allocations))
    assert optimum == Fraction(171, 5)

    untolled = [loads for loads in allocations if is_equilibrium(loads, (0,) * 4)]
    tolled = [loads for loads in allocations if is_equilibrium(loads, PAPER_TOLL)]
    assert untolled == [(2, 3, 1, 4)]
    assert tolled == [(1, 3, 1, 5), (2, 2, 1, 5), (2, 3, 1, 4)]

    print(f"Checked {len(allocations)} allocations. Optimal travel cost: {optimum}")
    for description, equilibria in (("Untolled", untolled), ("Tolled", tolled)):
        for loads in equilibria:
            cost = total_latency(loads)
            print(f"{description}: {loads}, travel cost {cost}, ratio {cost / optimum}")
    assert max(map(total_latency, tolled)) / optimum == Fraction(175, 171)


if __name__ == "__main__":
    main()
