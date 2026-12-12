#!/usr/bin/env python3

import heapq
import itertools as it
import sys
from math import prod

import networkx as nx


def total(block: str) -> int:
    cells = {(r, c): ch for r, row in enumerate(block.split()) for c, ch in enumerate(row) if ch != "#"}
    G = nx.Graph((p, q) for p in cells for q in ((p[0] + 1, p[1]), (p[0], p[1] + 1)) if q in cells)
    dist = nx.multi_source_dijkstra_path_length(G, [p for p, ch in cells.items() if ch == "S"])
    return sum(dist[p] for p, ch in cells.items() if ch == "@")


def broadcast(block):
    cells = {(r, c): ch for r, row in enumerate(block.split()) for c, ch in enumerate(row) if ch != "#"}
    G = nx.Graph((p, q) for p in cells for q in ((p[0] + 1, p[1]), (p[0], p[1] + 1)) if q in cells)
    dist = nx.multi_source_dijkstra_path_length(G, [p for p, ch in cells.items() if ch == "S"])
    h = lambda robots: max(dist[p] for p in robots)

    # Robots that share a cell move identically from then on, so a set merges them.
    start = frozenset(p for p, ch in cells.items() if ch == "@")
    tie = it.count()
    queue, seen = [(h(start), 0, next(tie), start)], {start}
    while queue:
        _, steps, _, robots = heapq.heappop(queue)
        if h(robots) == 0:
            return steps
        for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            nxt = frozenset((r + dr, c + dc) if (r + dr, c + dc) in cells else (r, c) for r, c in robots)
            if nxt not in seen:
                seen.add(nxt)
                heapq.heappush(queue, (steps + 1 + h(nxt), steps + 1, next(tie), nxt))


data = sys.stdin.read().split("\n\n")

one = [total(block) for block in data]
print("ONE:", prod(one))

two = [broadcast(block) for block in data]
print("TWO:", prod(two))
