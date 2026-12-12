#!/usr/bin/env python3

import re
import sys


ACC = 2026
INF = float("inf")


def parse(ln: str) -> tuple[int, int, float, float]:
    add, sub, op, v = re.fullmatch(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?", ln).groups()
    sign, const = (1, int(add)) if add else (-1, int(sub))
    if op is None:
        return sign, const, -INF, INF
    if op == "<":
        return sign, const, -INF, int(v) - 1
    return sign, const, int(v) + 1, INF


def clip(a: float, b: float, lo: float, hi: float) -> list[tuple[float, float]]:
    a, b = max(a, lo), min(b, hi)
    return [(a, b)] if a <= b else []


def merge(runs: list[tuple[float, float]]) -> list[tuple[float, float]]:
    out: list[tuple[float, float]] = []
    for a, b in sorted(runs):
        if out and a <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


steps = [parse(ln) for ln in sys.stdin.read().splitlines()]

acc = ACC
for sign, const, lo, hi in steps:
    if lo <= acc <= hi:
        acc = sign * acc + const
print("ONE:", acc)

runs = [(ACC, ACC)]
for sign, const, lo, hi in reversed(steps):
    nxt: list[tuple[float, float]] = []
    for a, b in runs:
        x, y = sorted((sign * (a - const), sign * (b - const)))
        nxt += clip(x, y, lo, hi) + clip(a, b, -INF, lo - 1) + clip(a, b, hi + 1, INF)
    runs = merge(nxt)
print("TWO:", sum(b - a + 1 for a, b in runs))
