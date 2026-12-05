#!/usr/bin/env python3

import re
import sys
from collections.abc import Callable


def parse(s: str) -> Callable:
    match list(s):
        case ["o", "c", "t"]:
            return lambda v: int(f"{v:o}")
        case ["b", "k", "s", "p"]:
            return lambda v: v // 10
        case ["*", a]:
            return lambda v: int(a) * v
        case ["/", a]:
            return lambda v: v // int(a)
        case [a, "-", ">", b]:
            return lambda v: int(str(v).replace(a, b))
        case [a]:
            return lambda v: 10 * v + int(a)

    raise RuntimeError


data = re.findall(r"\[(.*?)\]", sys.stdin.read())
keys = [parse(s) for s in data]

one = {0}
for _ in range(3):
    one = {f(v) for f in keys for v in one}

two = {0}
found = {0}
while found:
    found = {w for f in keys for v in two if (w := f(v)) < 10**4} - two
    two |= found


print("ONE:", sum(one))
print("TWO:", sum(two))
