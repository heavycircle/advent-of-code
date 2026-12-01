from __future__ import annotations

import datetime as dt
import os
import shutil
import stat
from pathlib import Path

import typer

from advent_of_code.api import AdventError, ui
from advent_of_code.core.fetch import fetch, get_cache_path, is_cached
from advent_of_code.core.readme import update_readme
from advent_of_code.core.utils import START_YEAR, days_in_year, validate_date


app = typer.Typer()


def get_challenge_dir(year: int, day: int) -> Path:
    """Path of a challenge's folder in the repo.

    Args:
        year (int): The year of the challenge.
        day (int): The day of the challenge.

    Returns:
        Path: The challenge folder.

    """
    return Path("challenges") / f"{year:04}" / f"day-{day:02}"


def link_inputs(year: int, day: int) -> None:
    """Symlink a challenge folder's real.txt and test.txt to the cache, keeping hand-made files.

    Args:
        year (int): The year of the challenge.
        day (int): The day of the challenge.

    """
    for file in ("real.txt", "test.txt"):
        source_file = get_cache_path(year, day, file)
        source_file.parent.mkdir(parents=True, exist_ok=True)
        source_file.touch(exist_ok=True)

        link_path = get_challenge_dir(year, day) / file
        if link_path.is_symlink():
            link_path.unlink()
        elif link_path.exists():
            ui.out_warning(f"Keeping existing {link_path}")
            continue
        os.symlink(source_file, link_path)


@app.command()
def init(year: int, day: int, lang: str = "py") -> None:
    """Make a new project directory.

    Args:
        year (int): The year of the challenge.
        day (int): The day of the challenge.
        lang (str, optional): The challenge default language.
            Defaults to python.

    """

    ui.out_info("Fetching Files...")
    fetch(year, day)

    ui.out_info("Making Directories...")
    challenge_dir = get_challenge_dir(year, day)
    challenge_dir.mkdir(parents=True, exist_ok=True)
    link_inputs(year, day)

    template_dir = Path("templates") / lang
    if template_dir.is_dir():
        for template_file in template_dir.iterdir():
            challenge_file = challenge_dir / template_file.name
            if not challenge_file.exists():
                shutil.copy(template_file, challenge_file)
        return

    challenge_file = challenge_dir / f"main.{lang}"
    if challenge_file.exists():
        return
    template_file = Path("templates") / f"main.{lang}"
    if template_file.exists():
        shutil.copy(template_file, challenge_file)
    else:
        ui.out_warning("No template file!")
        challenge_file.touch()

    st = os.stat(challenge_file)
    os.chmod(challenge_file, st.st_mode | stat.S_IEXEC)


@app.command("fetch")
def fetch_inputs(
    year: int | None = typer.Argument(None, help="Year to fetch; every unlocked day unless DAY is given."),
    day: int | None = typer.Argument(None, help="Single day to fetch."),
    all_years: bool = typer.Option(False, "--all", "-a", help="Fetch every unlocked day of every year."),
) -> None:
    """Cache real and test inputs, and link them into challenge folders that already exist.

    Args:
        year (int | None): Year to fetch.
        day (int | None): Single day to fetch.
        all_years (bool): Fetch every unlocked day of every year.

    Raises:
        AdventError: Neither or both of YEAR and --all were given.

    """
    if all_years == (year is not None):
        raise AdventError("Give a YEAR (and optional DAY), or --all")

    if year is not None and day is not None:
        dates = [(year, day)]
        uncached = dates
    else:
        years = range(START_YEAR, dt.date.today().year + 1) if year is None else [year]
        dates = [(y, d) for y in years for d in range(1, days_in_year(y) + 1) if validate_date(y, d)]
        uncached = [(y, d) for y, d in dates if not (is_cached(y, d, "real.txt") and is_cached(y, d, "test.txt"))]
        ui.out_info(f"Fetching {len(uncached)} uncached day(s)...")

    for y, d in uncached:
        fetch(y, d)

    linked = [(y, d) for y, d in dates if get_challenge_dir(y, d).is_dir()]
    for y, d in linked:
        link_inputs(y, d)
    ui.out_success(f"Linked inputs into {len(linked)} challenge folder(s)")


@app.command()
def readme(check: bool = typer.Option(False, "--check", help="Fail if the README is out of date.")) -> None:
    """Update the README solve counts and calendars.

    Args:
        check (bool): Fail if the README is out of date instead of writing it.

    """

    update_readme(check)
