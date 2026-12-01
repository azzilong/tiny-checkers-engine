# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/azzilong/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/azzilong/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A deterministic checkers engine (8x8 English draughts, OpenSpiel dialect)
in one file of standard-library Python, written for the make.fun
tiny-checkers competition (main.py at most 4,096 bytes).

## Design

- Bitboard move generation with compulsory captures, multi-jumps that must
  continue with the same piece, and crowning that ends the move.
- Alpha-beta search with iterative deepening to a fixed node budget
  (20,000 nodes per move, cumulative across iterations) plus a per-game
  node allowance (1,100,000) that tapers deterministically, so the 360 s
  trial clock is never the search's decision.
- Quiescence through forced captures, a transposition table, killer moves
  and a history table for ordering.
- Evaluation: material (man 100, king 200) plus piece-square terms and a
  trade term that rewards converting a material lead. The piece-square
  tables are adapted from the house engine's published BASE_PST
  (advance + centre + back-rank for men, centrality for kings).
- Deterministic: fixed node budgets only, no clock, no unseeded randomness.
  The same game history always produces the same moves, so a replay
  matches the live trial.

## Rules handled

No legal move loses; 40 plies without a capture draws; 400 plies draws.
The search treats both draw lines as 0 and prefers the fastest win.

## Files

- `main.py` — the whole engine (talks to the env at `MAKEFUN_ENV_URL`)
- `LICENSE` — MIT
- `README.md` — this file
