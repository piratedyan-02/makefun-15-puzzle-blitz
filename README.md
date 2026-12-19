[![make.fun](https://make.fun/badge/u-kin-15-puzzle-blitz-fastest-exact-solver-wins-adbfbb02.svg)](https://make.fun/bounty/u-kin-15-puzzle-blitz-fastest-exact-solver-wins-adbfbb02)
[![Rank](https://make.fun/badge/u-kin-15-puzzle-blitz-fastest-exact-solver-wins-adbfbb02/piratedyan-02/makefun-15-puzzle-blitz/rank.svg)](https://make.fun/bounty/u-kin-15-puzzle-blitz-fastest-exact-solver-wins-adbfbb02)
[![Reward](https://make.fun/badge/u-kin-15-puzzle-blitz-fastest-exact-solver-wins-adbfbb02/piratedyan-02/makefun-15-puzzle-blitz/reward.svg)](https://make.fun/bounty/u-kin-15-puzzle-blitz-fastest-exact-solver-wins-adbfbb02)

# 15 Puzzle Blitz: Fastest Exact Solver Wins

Entry for the make.fun bounty **"15 Puzzle Blitz: Fastest Exact Solver Wins"** ($10, https://make.fun/bounty/u-kin-15-puzzle-blitz-fastest-exact-solver-wins-adbfbb02), by @piratedyan-02. Closes 2026-12-28 09:00 UTC / Dec 28 16:00 WIB. Entry fee $1.85 — needs user's decision to pay.

`main.py` (Python 3.13, standard library only) reads N then an NxN board (3x3 to 4x4, 0 = blank) from the file named by argv[1] and prints the blank's U/D/L/R moves. Weighted A* (weight 3) with Manhattan distance plus linear-conflict heuristic; any exact solving sequence is accepted, so the weight trades path length for far fewer expansions. Verified by replaying move sequences on random-walk scrambles.

MIT license. Handed-over entry: graded and ranked, but ineligible for the prize without a recorded-session transcript bundle; submission needs the account owner's approval and Phantom signing.
