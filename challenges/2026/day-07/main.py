#!/usr/bin/env python3

import sys
from collections.abc import Iterator
from fractions import Fraction


Row = dict[str, Fraction]
Point = list[Fraction]


def equations() -> Iterator[tuple[list[tuple[str, int]], list[str]]]:
    for s in sys.stdin:
        name, rest = s.strip().split(" is ")
        if rest.startswith("at "):
            yield [(name, 1)], rest[3:].split(",")
        elif " from " in rest:
            off, rel = rest.split(" from ")
            yield [(name, 1), (rel, -1)], off.split(",")
        else:
            a, b = rest.removeprefix("between ").split(" and ")
            yield [(name, 2), (a, -1), (b, -1)], ["0", "0"]


def sub(row: Row, rhs: Point, c: Fraction, prow: Row, prhs: Point) -> None:
    for u, pc in prow.items():
        row[u] = row.get(u, Fraction()) - c * pc
        if not row[u]:
            del row[u]
    rhs[:] = [r - c * p for r, p in zip(rhs, prhs)]


pivots: dict[str, tuple[Row, Point]] = {}
for terms, consts in equations():
    row: Row = {}
    rhs: Point = [Fraction(int(v)) for v in consts]
    for v, k in terms:
        row[v] = row.get(v, Fraction()) + k
    for v in [v for v in row if v in pivots]:
        sub(row, rhs, row[v], *pivots[v])
    if not row:
        assert rhs == [0, 0], "contradictory input"
        continue
    v, c = next(iter(row.items()))
    row, rhs = {u: x / c for u, x in row.items()}, [r / c for r in rhs]
    for prow, prhs in pivots.values():
        if v in prow:
            sub(prow, prhs, prow[v], row, rhs)
    pivots[v] = row, rhs


def pos(name: str) -> str | None:
    if name not in pivots:
        return None
    row, rhs = pivots[name]
    return ",".join(map(str, rhs)) if len(row) == 1 else None


print(pos("SHOVEL"), pos("X"))
