from __future__ import annotations

import collections as cl
import datetime as dt
import pathlib
import re
import subprocess

from advent_of_code.api import AdventError, ui
from advent_of_code.core.utils import LAST_LONG_YEAR, LONG_DAYS, SHORT_DAYS


LANG_MAP = {".py": "Python", ".c": "C", ".bash": "Bash", ".asm": "ASM"}

ROOT = pathlib.Path(".")
README = ROOT / "README.md"

GOLD = ":star2:"
SILVER = ":star:"
SOLUTIONS = {f"main{ext}" for ext in LANG_MAP}
CALENDAR = re.compile(r"### (\d{4}) Challenges \(.*?\)\n\n.*?\n\n</td>", re.DOTALL)


def tracked_days() -> dict[tuple[int, int], set[str]]:
    """Map each (year, day) to the names of its git-tracked files.

    Only the index counts, so untracked work-in-progress never inflates the README.

    Returns:
        dict[tuple[int, int], set[str]]: File names keyed by (year, day).

    """
    out = subprocess.run(
        ["git", "ls-files", "--", "challenges"], capture_output=True, text=True, check=True, cwd=ROOT
    ).stdout

    days: dict[tuple[int, int], set[str]] = cl.defaultdict(set)
    for line in out.splitlines():
        parts = pathlib.PurePosixPath(line).parts
        if len(parts) != 4 or not parts[1].isdigit() or not parts[2].startswith("day-"):
            continue
        days[(int(parts[1]), int(parts[2].removeprefix("day-")))].add(parts[3])
    return days


def count_solves(days: dict[tuple[int, int], set[str]]) -> dict[str, int]:
    """Count one solve per language per day, from its `main.<ext>` file.

    Args:
        days (dict[tuple[int, int], set[str]]): Output of `tracked_days`.

    Returns:
        dict[str, int]: Solve count per language name.

    """
    counts = dict.fromkeys(LANG_MAP.values(), 0)
    for names in days.values():
        for ext, lang in LANG_MAP.items():
            if f"main{ext}" in names:
                counts[lang] += 1
    return counts


def star(names: set[str]) -> str:
    """Star for a day: `.silver` marks part 1 only, any solution file means gold.

    Args:
        names (set[str]): The day's tracked file names.

    Returns:
        str: The star emoji, or empty for an unsolved day.

    """
    if ".silver" in names:
        return SILVER
    return GOLD if names & SOLUTIONS else ""


def render_calendar(year: int, days: dict[tuple[int, int], set[str]]) -> str:
    """Render a year's heading and Monday-first calendar table.

    Args:
        year (int): The challenge year.
        days (dict[tuple[int, int], set[str]]): Output of `tracked_days`.

    Returns:
        str: The heading and table, ending just before `</td>`.

    """
    num_days = LONG_DAYS if year <= LAST_LONG_YEAR else SHORT_DAYS
    cells = [""] * dt.date(year, 12, 1).weekday()
    cells += [star(days.get((year, day), set())) for day in range(1, num_days + 1)]
    cells += [""] * (-len(cells) % 7)

    rows = [list("MTWRFSU")] + [cells[i : i + 7] for i in range(0, len(cells), 7)]
    widths = [max(3, *(len(row[col]) for row in rows)) for col in range(7)]
    lines = ["| " + " | ".join(cell.ljust(w) for cell, w in zip(row, widths, strict=True)) + " |" for row in rows]
    lines.insert(1, "| " + " | ".join("-" * w for w in widths) + " |")

    earned = sum(2 if cell == GOLD else 1 if cell == SILVER else 0 for cell in cells)
    return f"### {year} Challenges ({earned}/{num_days * 2})\n\n" + "\n".join(lines) + "\n\n</td>"


def render_readme(content: str) -> str:
    """Rewrite the language solve counts and every year's calendar.

    Args:
        content (str): The current README text.

    Returns:
        str: The README text with counts and calendars regenerated.

    """
    days = tracked_days()

    for lang, count in count_solves(days).items():
        pattern = re.compile(rf"(\|\s*{re.escape(lang)}\s*\| )(\d+)(\s*)\|", re.IGNORECASE)
        # Pad to the old cell width so the table stays prettier-aligned.
        content, found = pattern.subn(lambda m, n=count: f"{m[1]}{str(n).ljust(len(m[2]) + len(m[3]) - 1)} |", content)
        if not found:
            ui.out_warning(f"Could not update solve count for {lang}")

    return CALENDAR.sub(lambda m: render_calendar(int(m[1]), days), content)


def update_readme(check: bool = False) -> None:
    """Regenerate the README solve counts and calendars.

    Args:
        check (bool): Only verify the README is current; never write it.

    Raises:
        AdventError: The README is missing, or out of date in check mode.

    """
    if not README.exists():
        raise AdventError(f"{README} not found!")
    content = README.read_text()
    new_content = render_readme(content)

    if check:
        if new_content != content:
            raise AdventError("README is out of date, run `aoc readme`")
        ui.out_success("README is up to date")
        return

    README.write_text(new_content)
    ui.out_success("README Updated")
