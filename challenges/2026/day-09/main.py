#!/usr/bin/env python3

import sys
from collections.abc import Iterator


Cell = tuple[int, int]
Edge = frozenset[Cell]
Edges = dict[Edge, bool]


g: list[str] = [s.strip() for s in sys.stdin if s.strip()]
H, W = len(g), len(g[0])
D: dict[str, Cell] = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
SHAPE: dict[str, str] = {"|": "UD", "-": "LR", "F": "DR", "7": "DL", "L": "UR", "J": "UL"}
COST: dict[str, int] = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def ok(r: int, c: int) -> bool:
    return 0 <= r < H and 0 <= c < W and g[r][c] != "#"


cells: list[Cell] = [(r, c) for r in range(H) for c in range(W) if ok(r, c)]
EDGES: dict[Cell, dict[str, Edge]] = {
    (r, c): {d: frozenset({(r, c), (r + dr, c + dc)}) for d, (dr, dc) in D.items()} for r, c in cells
}

# Edge (pair of cells) -> connected or not; a missing key is unknown.
start: Edges = {}
for (r, c), es in EDGES.items():
    for d, k in es.items():
        if not ok(r + D[d][0], c + D[d][1]):
            start[k] = False
        elif g[r][c] in SHAPE:
            start[k] = d in SHAPE[g[r][c]]


def nbrs(E: Edges, p: Cell) -> list[Cell]:
    return [q for k in EDGES[p].values() if E.get(k) for q in k - {p}]


def components(E: Edges) -> Iterator[list[Cell]]:
    seen = set()
    for p in cells:
        if p in seen:
            continue
        comp: list[Cell] = []
        stack = [p]
        seen.add(p)
        while stack:
            comp.append(q := stack.pop())
            fresh = [n for n in nbrs(E, q) if n not in seen]
            seen.update(fresh)
            stack += fresh
        yield comp


def propagate(E: Edges, loop: bool) -> bool:
    """Applies forced edges in place, returning False on contradiction; `loop` adds the one-circuit rule."""
    changed = True
    while changed:
        changed = False
        for p in cells:
            ks = EDGES[p].values()
            on = sum(E.get(k) is True for k in ks)
            unk = [k for k in ks if k not in E]
            if on > 2 or on + len(unk) < 2:
                return False
            if unk and (on == 2 or on + len(unk) == 2):
                E.update(dict.fromkeys(unk, on < 2))
                changed = True
        if not loop:
            continue
        for comp in components(E):
            if len(comp) == len(cells):
                break
            degs = [len(nbrs(E, q)) for q in comp]
            if len(comp) > 1 and all(d == 2 for d in degs):
                return False
            ends = [q for q, d in zip(comp, degs) if d == 1]
            k = frozenset(ends)
            if len(ends) == 2 and k in EDGES[ends[0]].values() and k not in E:
                E[k] = False
                changed = True
    return True


def solve(E: Edges) -> Edges | None:
    if not propagate(E, True):
        return None
    k = next((k for p in cells for k in EDGES[p].values() if k not in E), None)
    if k is None:
        return E
    return solve(E | {k: True}) or solve(E | {k: False})


def score(E: Edges) -> int:
    total = 0
    for (r, c), es in EDGES.items():
        if all(k in E for k in es.values()):
            dirs = {d for d, k in es.items() if E[k]}
            shape = next(s for s, v in SHAPE.items() if set(v) == dirs)
            total += COST[shape] * (1 + r + 1000 * c)
    return total


E = dict(start)
propagate(E, False)
print("ONE:", score(E))

solved = solve(dict(start))
assert solved is not None, "no single circuit"
print("TWO:", score(solved))
