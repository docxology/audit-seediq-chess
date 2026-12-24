"""Independent reconstruction of Game Over v1.0, Figures 9 and 10.

This spells out an inferred finite game, using zero-based ranks with White
moving up. It is a standalone classical check; it uses no Seed IQ internals.
Run without arguments for Fig. 9, or with --all-sizes for Fig. 10 as well.
"""

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

import argparse
from collections import deque
from itertools import permutations, product

KING = tuple((a, b) for a, b in product(range(-1, 2), repeat=2) if a or b)
KNIGHT = tuple((a, b) for a, b in product(range(-2, 3), repeat=2) if abs(a * b) == 2)
EXPECTED = {
    (4, 4, "ordinary"): (101280, 30344),
    (4, 4, "knight-forward"): (101280, 57460),
    (4, 4, "king-no-retreat"): (101280, 34840),
    (4, 4, "king-forward"): (101280, 3864),
    (4, 5, "ordinary"): (260680, 98264),
    (4, 5, "king-forward"): (260680, 3944),
    (5, 5, "ordinary"): (663600, 286696),
    (5, 5, "king-forward"): (663600, 6464),
    (5, 6, "ordinary"): (1414620, 674900),
    (5, 6, "king-forward"): (1414620, 46278),
}


def positions(size):
    for white_king, black_king in permutations(range(size), 2):
        unoccupied = tuple(p for p in range(size) if p not in (white_king, black_king))
        for white_knight, black_knight in product((-1, *unoccupied), repeat=2):
            if white_knight >= 0 and white_knight == black_knight:
                continue
            for turn in range(2):
                yield white_king, black_king, white_knight, black_knight, turn


def successors(state, width, height, rule):
    pieces, turn = state[:4], state[4]
    for slot, steps, active_rule in (
        (turn, KING, rule if rule.startswith("king-") else "ordinary"),
        (turn + 2, KNIGHT, rule if rule == "knight-forward" else "ordinary"),
    ):
        if pieces[slot] < 0:
            continue
        file, rank = pieces[slot] % width, pieces[slot] // width
        for dx, dy in steps:
            progress = dy * (1 - 2 * turn)
            if active_rule.endswith("-forward") and progress <= 0:
                continue
            if active_rule == "king-no-retreat" and progress < 0:
                continue
            new_file, new_rank = file + dx, rank + dy
            if not (0 <= new_file < width and 0 <= new_rank < height):
                continue
            target = new_file + new_rank * width
            if target in (pieces[turn], pieces[turn + 2]):
                continue
            if target == pieces[1 - turn]:
                yield None
                continue
            child = list(pieces)
            child[slot] = target
            if target == child[3 - turn]:
                child[3 - turn] = -1
            yield (*child, 1 - turn)


def solve(width, height, rule):
    states = tuple(positions(width * height))
    ids = {state: i for i, state in enumerate(states)}
    previous = [[] for _ in states]
    remaining = [0] * len(states)
    values = [0] * len(states)
    known = deque()
    for i, state in enumerate(states):
        children = tuple(successors(state, width, height, rule))
        if not children or None in children:
            values[i] = 1 if children else -1
            known.append(i)
            continue
        remaining[i] = len(children)
        for child in children:
            previous[ids[child]].append(i)

    while known:
        child = known.popleft()
        for parent in previous[child]:
            if values[parent]:
                continue
            if values[child] == -1:
                values[parent] = 1
            else:
                remaining[parent] -= 1
                if remaining[parent]:
                    continue
                values[parent] = -1
            known.append(parent)

    # Any unresolved state can stay within the unresolved region against
    # an opponent who also avoids losing, giving a draw on infinite play.
    draws = values.count(0)
    result = len(states), draws
    assert result == EXPECTED[(width, height, rule)], (result, width, height, rule)
    print(f"{width} files x {height} ranks, {rule}: {draws}/{len(states)} draws")

    if (width, height) == (4, 4) and rule in ("ordinary", "king-forward"):
        white_winner = values[ids[(1, 13, 0, 12, 0)]]
        black_winner = values[ids[(0, 15, 1, 14, 0)]]
        expected = (0, 0) if rule == "ordinary" else (1, -1)
        assert (white_winner, black_winner) == expected
        print(f"  Two starting placements, from White's perspective: {expected}")

    return values


def transitions():
    # State enumeration uses the same positions() order for both rules.
    from collections import Counter

    counts = Counter(zip(solve(4, 4, "ordinary"), solve(4, 4, "king-forward")))
    table = [[counts[a, b] for b in (1, 0, -1)] for a in (1, 0, -1)]
    assert table == [[55256, 1500, 9708], [15008, 2240, 13096], [408, 124, 3940]]
    print("Ordinary rows, forward-only columns, W/D/L for mover", table)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all-sizes", action="store_true")
    parser.add_argument("--transitions", action="store_true")
    options = parser.parse_args()
    if options.transitions:
        return transitions()
    for width, height, rule in EXPECTED:
        if options.all_sizes or (width, height) == (4, 4):
            solve(width, height, rule)


if __name__ == "__main__":
    main()
