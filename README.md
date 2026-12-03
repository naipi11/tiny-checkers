[![tiny-checkers-01](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/naipi11/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/naipi11/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# tiny-checkers

A 4 KB checkers engine for the [make.fun tiny-checkers-01 bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201): 8x8 English draughts in the OpenSpiel dialect (compulsory capture, free choice among captures, multi-jumps continue, crowning ends the move, no flying kings).

## Engine

`main.py` is the whole engine (4,080 bytes, Python 3.13 standard library only). It speaks the trial protocol over HTTP: it polls `POST /game` and answers with `POST /move`, reading the position and legal moves the environment serves.

- **Board:** 32-bit bitboards (black, white, kings), precomputed step/jump tables.
- **Search:** negamax with alpha-beta, iterative deepening at the root under a fixed **15,000-node** per-move budget (first iteration uncapped, later iterations dropped whole if they pass the budget). No clock reads, no randomness: the same input always gives the same move.
- **Transposition table** (single-int keys, EXACT/LOWER/UPPER, mate scores adjusted by ply), **killer/history** ordering, and **capture extension** (quiescence through forced captures) so a leaf is never a position with a capture to make.
- **Move ordering:** transposition move, then captures by pieces taken (kings count double), then crowning moves, then history.
- **Evaluation** (side to move): man 100, king 130; piece-square tables for advancement, centralisation, back-rank guard and edge penalties; a trade term that rewards the side ahead in material as pieces come off. Scores mirror the house referee's conventions.

## Results (local practice, trial-0)

- 15,000 nodes/move: 24 games, **Elo 1,279** (4 won / 15 drawn / 5 lost), total think 199.8 s of the 360 s clock, max move 0.67 s. Competitive with the nodes-32k house level (4 won / 13 drawn / 2 lost against it).
- Move generation verified against the environment's legal-move lists over full trials with zero mismatches; deterministic (identical reruns).

## Files

- `main.py` — the engine.
- `LICENSE` — MIT.
- `.makefun/owner.json` — claim file naming the payout wallet.
