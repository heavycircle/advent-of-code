#!/usr/bin/env python3

import itertools as it
import sys

import networkx as nx


G = nx.Graph((a, c) for a, b in (ln.strip().split("-") for ln in sys.stdin) for c in b.split(","))
print("ONE:", nx.center(G)[0])

anchors = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

n = int(len(G) ** 0.5) - 1
A = next(v for v in G if G.degree(v) == 2)
dA = nx.shortest_path_length(G, A)
B = next(v for v in G if G.degree(v) == 2 and dA[v] == n)
dB = nx.shortest_path_length(G, B)
pos = {v: ((dA[v] - dB[v] + n) // 2, (dA[v] + dB[v] - n) // 2) for v in G}

for sx, sy, swap in it.product((1, -1), (1, -1), (0, 1)):

    def t(v):
        x, y = pos[v][::-1] if swap else pos[v]
        return sx * x, sy * y

    ox, oy = (anchors["1"][i] - t("1")[i] for i in (0, 1))
    if all((t(k)[0] + ox, t(k)[1] + oy) == p for k, p in anchors.items()):
        print("TWO:", t("2026")[0] + ox, t("2026")[1] + oy)
