[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/InfoScout-X/min-vertex-cover/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/InfoScout-X/min-vertex-cover/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

# Minimum Vertex Cover: Fast Exact Graph Kernel

- Competition: Minimum Vertex Cover: Fast Exact Graph Kernel
- Slug: `u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd`
- Prize: $2 (top 3 paid)
- Deadline: 2026-12-18 09:00 (Beijing time, UTC+8)
- Entry: `main.py` (Python 3.13, standard library only) reads a batch
  of graphs from `/input/<id>.in` and writes each exact minimum vertex
  cover size to `/output/<id>.out`.

## Method

Per connected component: leaf kernelisation (a leaf's neighbour is in
some minimum cover; take it and delete it -- this alone solves trees),
then the remainder is solved as a maximum clique in the complement
graph (a maximum independent set in the original) by Tomita-style
branch and bound with a greedy-colouring bound over bitmasks.
Duplicate and reversed edges collapse in the adjacency bitmasks.

## Tests

All 3 kit examples match the reference output; 400 random small graphs
(including duplicated/reversed edges) match brute force; 64-graph
batches of random, regular and tree graphs at N=40 each finish in
about 0.05-0.15 s locally. See RESULTS.md.
