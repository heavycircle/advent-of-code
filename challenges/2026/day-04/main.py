#!/usr/bin/env python3

import itertools as it
import sys


def split_code(code: str, length: int) -> list[str]:
    return [code[i : i + length] for i in range(0, len(code), length)]


def check_split(splits: list[str]) -> bool:
    return all(len(set(col) - {"?"}) <= 1 for col in it.zip_longest(*splits, fillvalue="?"))


def check_code(code: str) -> int:
    for length in range(1, len(code) + 1):
        if check_split(split_code(code, length)):
            return length

    return -1


data = [s.strip() for s in sys.stdin.readlines()]

print("ONE:", sum(check_code(c) for c in data))
print("TWO:", check_code("".join(data)))
