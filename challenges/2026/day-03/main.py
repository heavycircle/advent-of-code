#!/usr/bin/env python3

import itertools as it
import sys


data = [list(s.strip()) for s in sys.stdin.readlines()]
points = {(x, y) for y, c in enumerate(data) for x, r in enumerate(c) if r == "#"}

one = sum(
    1
    for (ax, ay), (bx, by) in it.combinations(sorted(points), 2)
    if ay == by and (ax, ay + bx - ax) in points and (bx, by + bx - ax) in points
)
print("ONE:", one)

two = (
    sum(
        1
        for (ax, ay), (bx, by) in it.permutations(points, 2)
        if (ax - by + ay, ay + bx - ax) in points and (bx - by + ay, by + bx - ax) in points
    )
    // 4
)
print("TWO:", two)
