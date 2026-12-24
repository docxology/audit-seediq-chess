"""Count raw orthodox KBNK placements under the stated legality filter.

Count placements with distinct pieces and nonadjacent kings. If White is to
move, reject a position with Black already in check. This is a placement
census, not a reachability proof, distance-to-mate computation, or tablebase.
"""

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

from itertools import permutations

SQUARES = tuple(range(64))


def delta(first, second):
    return second % 8 - first % 8, second // 8 - first // 8


def bishop_checks(bishop, black_king, white_king, knight):
    dx, dy = delta(bishop, black_king)
    if abs(dx) != abs(dy):
        return False
    step = (1 if dx > 0 else -1) + 8 * (1 if dy > 0 else -1)
    ray = range(bishop + step, black_king, step)
    return white_king not in ray and knight not in ray


def count_placements():
    white_to_move = 0
    black_to_move = 0
    for white_king, black_king in permutations(SQUARES, 2):
        if max(map(abs, delta(white_king, black_king))) == 1:
            continue
        open_squares = set(SQUARES) - {white_king, black_king}
        attacking_knights = {
            square
            for square in open_squares
            if sorted(map(abs, delta(black_king, square))) == [1, 2]
        }
        black_to_move += 62 * 61
        for bishop in open_squares:
            candidates = open_squares - attacking_knights - {bishop}
            for knight in candidates:
                if not bishop_checks(bishop, black_king, white_king, knight):
                    white_to_move += 1
    return white_to_move, black_to_move


if __name__ == "__main__":
    counts = count_placements()
    assert counts == (10_875_504, 13_660_584), counts
    print(
        f"White to move: {counts[0]:,}; Black to move: {counts[1]:,}; total: {sum(counts):,}"
    )
