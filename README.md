# 64 Maze Blitz — Fastest Python Solver

[![make.fun bounty](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/ciqqqs-stack/makefun-dec14-maze64/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/ciqqqs-stack/makefun-dec14-maze64/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Minimum 4-directional steps from `S` to `E` for up to 64 mazes
(2..120 per side, at most 250,000 cells total), `-1` when unreachable.
Correctness first, then raw CPU speed, Python 3.13 standard library
only, no network.

How it stays fast, all benchmarked against deque BFS and bidirectional
BFS (which lost on open and corridor mazes):

- The input is read once and split in C; no per-cell parsing.
- Each maze is copied into a flat `bytearray` padded with a wall
  border, so neighbours are plain `±1` / `±width` index arithmetic —
  no bounds checks, no modulo, no tuples.
- Visited cells are marked by overwriting them with `#`, so there is
  no distance array and no visited set.
- BFS runs level by level over two lists with the four neighbours
  unrolled; the goal is detected the moment it is generated, so the
  search stops at the exact minimum distance.

## Usage

```sh
python3 main.py
```

Reads the single input file in `/input` (`<id>.in`) and writes
`/output/<id>.out`, one answer per line. For local testing,
`argv[1]` / `argv[2]` (input/output file or directory) and the
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` environment variables
override the defaults.

## License

MIT
