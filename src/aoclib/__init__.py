"""Advent of Code Python utilities."""

from __future__ import annotations

import sys

from advent_of_code.core.fetch import get_cache_path


def get_data(year: int, day: int) -> str:
    """Get the input data for a specified year and day from the `aoc fetch` cache.

    Args:
        year (int): Year of challenge.
        day (int): Day of challenge.

    Returns:
        str: Input data contents.

    """
    infile = get_cache_path(year, day, "real.txt")
    if not infile.is_file():
        print(f"get_data: missing input file {infile} (run `aoc fetch {year} {day}`)")
        sys.exit(1)

    return infile.read_text()
