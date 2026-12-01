[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/careei/careei-tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/careei/careei-tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers-01: a 4 KB checkers engine

`main.py` is the whole engine (Python 3.13, standard library only, at most
4,096 bytes). It plays the gauntlet through the env at `MAKEFUN_ENV_URL`:
`POST /game {}` serves the game in play, `POST /move {"game": n, "move":
"c3d4"}` plays a move.

## How it plays

- Bitboards over the 32 dark squares, with precomputed step/jump tables.
- Negamax alpha-beta with a transposition table, killer moves and a
  history table, ordered by the table move, captures, crowning, killers.
- Quiescence through every forced capture, so a leaf never has a capture
  to make; the 40-ply no-capture draw and the 400-ply cap are part of the
  search, as is the loss for having no legal move.
- Evaluation: material (man 100, king 130), piece-square terms for men
  and kings, and a trade term that grows as pieces come off.
- Iterative deepening under a fixed node budget per move (20,000 nodes
  for the trial's first 999 moves, 12,000 after, so a long trial stays
  inside its 360-second clock), never a clock: the same position always
  gets the same move, so a replayed trial plays the same games.
- A move carries the whole jump path, so the exact squares are sent to
  the env; captures are compulsory and a jump that can go on must go on.

## Rules

English draughts in OpenSpiel's dialect: Black moves first, captures are
compulsory with a free choice among them, a jump that can go on must go
on with the same piece, crowning ends the move, no flying kings, no draw
by repetition.

---

<sub>Entered on [make.fun](https://make.fun/?ref=k331nctw&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
