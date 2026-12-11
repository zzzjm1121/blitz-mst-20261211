# Minimum Spanning Tree Blitz

[![Competition](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zzzjm1121/blitz-mst-20261211/rank.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zzzjm1121/blitz-mst-20261211/reward.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

My entry for the make.fun competition "Minimum Spanning Tree Blitz: Fastest Solver Wins".

`main.py` (Python 3.13, standard library only) reads the graph from
`/input/<id>.in` and writes the exact MST total weight to `/output/<id>.out`,
or `-1` when the graph is not connected.

## Algorithm

Kruskal's algorithm with an iterative union-find (path halving, union by
attaching one root under the other):

1. Parse the whole input at once with `map(int, data.split())` — fast C-level
   tokenising, and exact Python integers throughout, so weights up to
   2^62 - 1 and totals past 2^63 stay exact (no floats anywhere).
2. Build the edge list as `(weight, u, v)` triples with slice `zip` and sort
   once by weight.
3. Scan edges in order, joining different components and adding the weight,
   stopping as soon as `n - 1` edges are taken. Loops join a vertex to itself
   and are skipped; repeated edges are kept and the lightest usable one wins.
4. If fewer than `n - 1` edges were taken the graph is disconnected: `-1`.
   A single vertex with no edges answers `0`.

## How to run it

```bash
python3 main.py
```
