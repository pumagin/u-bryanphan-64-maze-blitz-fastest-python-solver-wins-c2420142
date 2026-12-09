# 64-Maze Blitz — Fastest Python Solver

[![64-Maze Blitz](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/competitions/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/pumagin/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/competitions/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/pumagin/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/competitions/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast exact shortest-path solver for batches of grid mazes, written for the
[64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/competitions/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
competition on make.fun. For each maze it prints the fewest 4-directional
steps from `S` to `E`, or `-1` when `E` is unreachable.

## How it works

- **File in / file out.** Reads the single `<id>.in` batch from
  `MAKEFUN_INPUT_DIR` (default `/input`) and writes `<id>.out` to
  `MAKEFUN_OUTPUT_DIR` (default `out/` next to the script). No stdin/stdout.
- **Flat padded grid.** Each maze becomes one `bytearray` with a `#` border,
  so neighbour checks need no bounds tests and rows never run together.
- **Bidirectional BFS.** Two flat distance lists (`da` from `S`, `db` from
  `E`) built in C with `bytes.translate` — walls are sentinel `254`, open
  unvisited cells `255`, so the hot loop is a single list-index test per
  neighbour and never touches a tuple, dict or set. The search expands
  strictly one layer per side per round; when a layer first meets the other
  side, the minimum meeting length over that whole layer is the answer.
  This halves the explored area on open grids and stops almost immediately
  when `S` or `E` sits in a small walled pocket.
- **Fast parse.** The whole input is read as bytes once and split on `b"\n"`;
  `S`/`E` are located with C-level `find`.

## Run

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3.13 main.py
```

Python 3.13, standard library only, no network.

---

Referral code: `z9221bm1`
