# Tiny checkers engine

A 4 KB English draughts engine in pure Python 3.13 (standard library only).

`main.py` plays the trial through the env at `MAKEFUN_ENV_URL` (`POST /game`,
`POST /move`). It is a bitboard alpha-beta engine: fixed node budget
(25,000 nodes a move, never a clock), iterative deepening to depth 10,
transposition table, capture-first move ordering, quiescence on captures.
Evaluation is material (man 100, king 280) plus piece-square terms for
advancement, centre control and back-rank guards, with an endgame trade term.

Deterministic: the same position always gets the same move.
