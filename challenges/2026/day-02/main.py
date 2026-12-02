#!/usr/bin/env python3

import sys


BASE = "roygbv"

data = list(sys.stdin.read().strip())


def distance(s: list[str]) -> int:
    return sum((BASE.index(b) - BASE.index(a) - 1) % len(BASE) + 1 for a, b in zip(s, s[1:], strict=False))


print("ONE:", distance(["r"] + data))

part2 = sorted(data, key=lambda c: -BASE.index(c) % len(BASE))
print("TWO:", distance(["r"] + part2))

print("TWO:", len(data) * len(BASE) - max(-BASE.index(c) % len(BASE) for c in set(data)))
