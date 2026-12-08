#!/usr/bin/env python3

import math
import sys


data = [b for _, b in (ln.strip().split(": ") for ln in sys.stdin)]
seed, ps, pl = data[0], int(data[1]), int(data[2])


def char_at(p: int, seed: str) -> str:
    """Find an offset by walking back to the beginning.

    Step N writes N letters at positions L + N(N-1)/2 to L + N(N+1)/2 - 1.
    This range is [N-1, 2N-2).
    Since these are triangular numbers, we can invert them using (sqrt(8N+1)+1)/2.
    We need to do this until we find a character in the original string (its mirror).
    """
    L = len(seed)
    while p >= L:
        q = p - L
        N = (math.isqrt(8 * q + 1) + 1) // 2
        p = 2 * N - 2 - (q - N * (N - 1) // 2)
    return seed[p]


def run(seed: str, ps: int, pl: int) -> str:
    return "".join(char_at(n, seed) for n in range(ps - 1, ps + pl - 1))


print("ONE:", run(seed, ps, pl))
print("TWO:", run(seed, ps + 100000000000000, pl))
