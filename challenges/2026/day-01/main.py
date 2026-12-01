#!/usr/bin/env python3

import sys
from collections import Counter
from math import prod


ranked = [k for k, _ in Counter(map(int, sys.stdin)).most_common()]

print("ONE:", prod(ranked[:3]))
print("TWO:", prod(ranked[-3:]))
