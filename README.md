# Tiny Maze Shortest Path

[![make.fun](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

An entry for the make.fun bounty [Tiny Maze Shortest Path: Fewest Python Bytes Wins](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d).

`main.py` reads a batch of mazes from `MAKEFUN_INPUT_DIR` (or `/input`) and, for
each maze, runs a 4-direction breadth-first search from `S` to `E` to find the
fewest steps between them, or `-1` when `E` is unreachable. Results are written
to `MAKEFUN_OUTPUT_DIR` (or `/output`).

Run it directly with Python 3.13:

```
python3.13 -P -s main.py
```
