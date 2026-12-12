#!/usr/bin/env python3

import re
import sys

import networkx as nx


rooms = {
    n: (a.split(), b.split())
    for n, a, b in re.findall(r'Room "(.)":\n\n(.*?)\n\n(.*?)(?:\n\n|$)', sys.stdin.read(), re.S)
}
N = len(rooms["T"][0])
m, E = N // 2, [(-1, 0), (0, 1), (1, 0), (0, -1)]  # door sides: top, right, bottom, left


def ports(G: nx.Graph, doors: list) -> dict:
    return {
        (s, t): d
        for s, a in enumerate(doors)
        for t, d in enumerate(nx.single_source_dijkstra_path_length(G, a).get(b) for b in doors)
        if d is not None
    }


def mundane(b: list[str]) -> dict:
    G = nx.grid_2d_graph(N, N)
    G.remove_nodes_from((r, c) for r in range(N) for c in range(N) if b[r][c] == "#")
    return ports(G, [(m + dr * m, m + dc * m) for dr, dc in E])


def expand(grid: list[str], D: dict) -> dict:
    G = nx.Graph()
    for r in range(N):
        for c in range(N):
            G.add_weighted_edges_from(((r, c, s), (r, c, t), d) for (s, t), d in D[grid[r][c]].items())
            G.add_edges_from([((r, c, 1), (r, c + 1, 3)), ((r, c, 2), (r + 1, c, 0))], weight=1)
    return ports(G, [(m + dr * m, m + dc * m, s) for s, (dr, dc) in enumerate(E)])


D = {n: mundane(b) for n, (_, b) in rooms.items()}
for _ in range(9):
    D = {n: expand(a, D) for n, (a, _) in rooms.items()}
print("ONE:", D["T"][3, 1])
