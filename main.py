#!/usr/bin/env python3
"""Minimum Vertex Cover: Fast Exact Graph Kernel.

Reads a batch of undirected graphs from /input/<id>.in and writes the
exact minimum vertex cover size of each to /output/<id>.out.

Method, per connected component:
  * leaf kernelisation -- a leaf's neighbour belongs to some minimum
    cover, so take it and delete it (this alone solves trees);
  * what remains is solved as a maximum clique in the complement
    graph (a maximum independent set here), by Tomita-style branch
    and bound with a greedy-colouring bound over bitmasks.
Answer for a component = forced vertices + (vertices left - clique).
Standard library only.
"""

import os


def max_clique(cadj, mask):
    """Size of a maximum clique in the graph given by bitmask rows."""
    # Greedy lower bound: grow a clique from the highest-degree vertex.
    best = 0
    cand = mask
    size = 0
    while cand:
        bv, bd, x = -1, -1, cand
        while x:
            b = x & -x
            v = b.bit_length() - 1
            d = (cadj[v] & cand).bit_count()
            if d > bd:
                bd, bv = d, v
            x ^= b
        size += 1
        cand &= cadj[bv]
    best = size

    def expand(r, depth):
        nonlocal best
        # Greedy colouring of r: same colour = pairwise non-adjacent,
        # so depth + colour bounds any clique through that vertex.
        order = []
        colors = []
        p = r
        color = 0
        while p:
            color += 1
            q = p
            while q:
                b = q & -q
                v = b.bit_length() - 1
                order.append(v)
                colors.append(color)
                p &= ~b
                q &= ~b
                q &= ~cadj[v]
        for i in range(len(order) - 1, -1, -1):
            if depth + colors[i] <= best:
                return
            v = order[i]
            new_r = r & cadj[v]
            if new_r:
                expand(new_r, depth + 1)
            elif depth + 1 > best:
                best = depth + 1
            r &= ~(1 << v)

    expand(mask, 0)
    return best


def cover(adj, mask):
    """Exact minimum vertex cover size of the subgraph induced by mask."""
    forced = 0
    # Leaf kernelisation + drop isolated vertices, until neither applies.
    while True:
        leaf_neighbour = -1
        x = mask
        while x:
            b = x & -x
            v = b.bit_length() - 1
            nb = adj[v] & mask
            d = nb.bit_count()
            if d == 0:
                mask &= ~b
            elif d == 1:
                leaf_neighbour = nb.bit_length() - 1
            x ^= b
        if leaf_neighbour < 0:
            break
        forced += 1
        mask &= ~(1 << leaf_neighbour)
    if not mask:
        return forced
    # Split into connected components and solve each apart.
    first = (mask & -mask).bit_length() - 1
    seen = 1 << first
    stack = [first]
    while stack:
        u = stack.pop()
        nb = adj[u] & mask & ~seen
        while nb:
            b = nb & -nb
            seen |= b
            stack.append(b.bit_length() - 1)
            nb ^= b
    if seen != mask:
        return forced + cover(adj, seen) + cover(adj, mask & ~seen)
    # Complement adjacency within this component; cover = k - clique.
    cadj = [0] * 40
    x = mask
    while x:
        b = x & -x
        v = b.bit_length() - 1
        cadj[v] = mask & ~adj[v] & ~b
        x ^= b
    return forced + mask.bit_count() - max_clique(cadj, mask)


def solve_one(n, edges):
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    active = 0
    for i in range(n):
        if adj[i]:
            active |= 1 << i
    return cover(adj, active) if active else 0


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        nums = list(map(int, fh.read().split()))
    out = []
    i = 1
    for _ in range(nums[0]):
        n, m = nums[i], nums[i + 1]
        i += 2
        adj = [0] * n
        for _ in range(m):
            u, v = nums[i], nums[i + 1]
            adj[u] |= 1 << v
            adj[v] |= 1 << u
            i += 2
        active = 0
        for v in range(n):
            if adj[v]:
                active |= 1 << v
        out.append(str(cover(adj, active) if active else 0))
    with open("/output/" + name[:-2] + "out", "w") as fh:
        fh.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
