# 64-Maze Blitz — Fastest Python Solver

A fast Python 3.13 (standard library only) shortest-path solver for batches of
grid mazes. For each maze it returns the minimum number of 4-directional steps
from `S` to `E`, or `-1` when `E` is unreachable.

## How it works

Each maze is copied once into a flat `bytearray` padded with a one-cell wall
border, so neighbour lookups need no bounds checks. A layer-by-layer
breadth-first search runs over plain integer cell indices; visited cells are
marked by writing a wall byte into the grid copy, so each cell costs a single
byte comparison. The program reads the batch from `/input/<id>.in` and writes
one answer line per maze to `/output/<id>.out` (file I/O only — stdin/stdout
are never used).

## Badges

[![Bounty](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Riodisyaaa/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Riodisyaaa/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142
