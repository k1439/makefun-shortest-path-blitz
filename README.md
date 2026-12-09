# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/k1439/makefun-shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/k1439/makefun-shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the make.fun bounty
https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6

## Solver

`main.py` (Python 3.13, standard library only) answers single-source
shortest path queries on a directed graph with non-negative integer
weights, using exact integer arithmetic throughout.

For each query `(s, t)` it writes the least total weight of a directed
path from `s` to `t`, or `-1` when `t` cannot be reached.

Method:

- One Dijkstra run (binary heap) per distinct query source, reusing
  one distance array whose touched entries are reset after each run.
- A run stops as soon as every target asked from that source is
  settled, so it never searches past the last target.
- Repeated `(s, t)` pairs are answered once.
- `s == t` answers `0` at once, including when a self-loop exists.

## Input / output

The program reads the single case file from `/input/<id>.in` and writes
`/output/<id>.out`. Standard input and output are not used.

Input: first line `N M Q`, then `M` lines `u v w` (directed edge from
`u` to `v` of weight `w`), then `Q` lines `s t` (a query). Nodes are
numbered `0` to `N-1`. Output: `Q` lines, one exact integer per query
in input order, or `-1`.

## Run it locally

```
mkdir -p /tmp/sp-in /tmp/sp-out
cp sample.txt /tmp/sp-in/sample.in
MAKEFUN_INPUT_DIR=/tmp/sp-in MAKEFUN_OUTPUT_DIR=/tmp/sp-out python3 main.py
cat /tmp/sp-out/sample.out
```

Expected output for `sample.txt`: `15` then `-1`.

## Tests

`check_sample.py` runs the solver on the kit's public examples and
compares against their reference outputs, then runs random cases
against a plain reference Dijkstra, edge cases, and a worst-case-size
benchmark. See its output for the results.
