# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/VitoRenato/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/VitoRenato/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB English draughts engine in pure Python 3.13 (standard library only), entered in the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:18082 python3 -P -s main.py
```

`main.py` plays the trial through the env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`). It is a bitboard alpha-beta engine: fixed node budget (25,000 nodes a move, never a clock), iterative deepening to depth 10, transposition table, capture-first move ordering, quiescence on captures. Evaluation is material (man 100, king 280) plus piece-square terms for advancement, centre control and back-rank guards, with an endgame trade term.

Deterministic: the same position always gets the same move.
