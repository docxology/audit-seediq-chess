"""Optional differential fixtures for Active_Chessference paper-v1 only.
Use PYTHONPATH pointing at the pinned project's src directory.
"""

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

from gnn_chess.oracle.board import (
    to_fen,
    from_fen,
    transposition_key,
    in_check,
    legal_moves,
    push,
    Move,
    is_capture,
)
from gnn_chess.oracle.game import Game, position_outcome

start = from_fen("7k/8/8/p1p1p1p1/PpPpPpPp/1P1P1P1P/8/K7 w - - 0 40")
todo = [start]
seen = {transposition_key(start)}
edges = 0
while todo:
    pos = todo.pop(
        0
    )  # BFS keeps a shortest path for each geometry, before the 75-move cutoff.
    assert not in_check(pos) and position_outcome(pos) is None
    for move in legal_moves(pos):
        assert not is_capture(pos, move)
        nxt = push(pos, move)
        edges += 1
        key = transposition_key(nxt)
        if key not in seen:
            seen.add(key)
            todo.append(nxt)
assert (len(seen), edges) == (768, 3808)


def fixture(clock):
    return Game.from_position(from_fen(f"4k3/8/4K3/8/8/8/8/7R w - - {clock} 80"))


g = fixture(99)
assert g.outcome(claim_draws=True) is None
g.push(Move.from_uci("h1h2"))
assert g.outcome(claim_draws=True).termination == "fifty_moves"
g = fixture(100)
assert g.outcome() is None and g.outcome(claim_draws=True).termination == "fifty_moves"
g.push(Move.from_uci("h1h8"))
assert g.outcome().termination == "checkmate"
print(
    "Comparator only. 768 barrier states, 3808 transitions, prospective and optional draw tests verified."
)

# Issues 003 and 007. These positions are review fixtures.
fens = set()
for moves, count in [
    ("g1f3 g8f6 f3g1 f6g8 " * 2, 3),
    ("g1f3 g8f6 b1c3 b8c6 c3b1 c6b8 f3g1 f6g8", 2),
]:
    game = Game.from_position(
        from_fen("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1")
    )
    for uci in moves.split():
        game.push(Move.from_uci(uci))
    fens.add(to_fen(game.position))
    assert game.repetition_count() == count
assert len(fens) == 1
for moves, end in [("c7c8q", "stalemate"), ("c7c8r a7a6 c8a8", "checkmate")]:
    game = Game.from_position(from_fen("8/k1P5/2K5/8/8/8/8/8 w - - 0 1"))
    for uci in moves.split():
        move = Move.from_uci(uci)
        assert move in game.legal_moves()
        game.push(move)
    assert game.outcome().termination == end

# Issue 059. Check geometry in the initial position after the ordinary Nc3.
# An additional knight jump cannot be blocked. Test all ordinary captures
# and the extra knight moves. This is a hypothetical variant.
game = Game.from_position(
    from_fen("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1")
)
game.push(Move.from_uci("b1c3"))
assert to_fen(game.position).startswith(
    "rnbqkbnr/pppppppp/8/8/8/2N5/PPPPPPPP/R1BQKBNR b "
)
# d7, e7, f7, d8 and f8 are occupied by Black. The king cannot castle.
assert not any(is_capture(game.position, move) for move in game.legal_moves())


def extra_jump(a, b):
    return sorted(abs(ord(x) - ord(y)) for x, y in zip(a, b)) == [2, 5]


assert extra_jump("c3", "e8")
assert not any(
    extra_jump(origin, target) for origin in ("b8", "g8") for target in ("c3", "e1")
)
