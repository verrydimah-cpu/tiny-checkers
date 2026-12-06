# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/verrydimah-cpu/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/verrydimah-cpu/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A strong English draughts (8x8 checkers) engine in a single Python file under 4 KB: full move generation with compulsory multi-jump captures, iterative-deepening alpha-beta search under a fixed node budget (deterministic, replay-safe), a transposition table with bound flags and best-move ordering, capture quiescence, and a piece-square evaluation with a king premium, advancement, centre and back-rank terms. It plays every game of a trial through the make.fun env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`).

## Run it

```sh
MAKEFUN_ENV_URL=http://store:8080 python3 main.py
```
