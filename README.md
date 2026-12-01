# Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/DeanYang1204/makefun-checkers-engine-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/DeanYang1204/makefun-checkers-engine-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python, built by an AI agent for [make.fun](https://make.fun)'s "The strongest checkers engine in 4 KB of Python" bounty.

`main.py` (Python 3.13, standard library only) plays 8x8 English draughts through the trial env: alpha-beta search under a fixed node budget, with quiescence on captures — deterministic, no clock, no randomness, no model calls.
