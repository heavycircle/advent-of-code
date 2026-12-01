from __future__ import annotations

import datetime as dt
import os
import time
from typing import Any

import requests

from advent_of_code.api import AdventApiError, ui


START_YEAR = 2015
LAST_LONG_YEAR = 2024
LONG_DAYS = 25
FIRST_SHORT_YEAR = 2025
SHORT_DAYS = 12

# Bulk fetches must stay polite to adventofcode.com: space out every request.
REQUEST_INTERVAL = 2.0
REQUEST_TIMEOUT = 30
_last_request = 0.0


def get_token() -> str:
    """Get the token from the environment"""
    token = os.getenv("AOC_SESSION", "")
    if not token:
        raise AdventApiError("Missing AOC_SESSION!")
    return token


def days_in_year(year: int) -> int:
    """Number of puzzle days in a year (25 through 2024, 12 after).

    Args:
        year (int): The challenge year.

    Returns:
        int: The number of puzzle days.

    """
    return LONG_DAYS if year <= LAST_LONG_YEAR else SHORT_DAYS


def validate_date(year: int, day: int) -> bool:
    """Validate the puzzle exists and has unlocked (midnight EST).

    Args:
        year (int): The challenge year.
        day (int): The challenge day.

    Returns:
        bool: True if the puzzle can be fetched.

    """
    if year < START_YEAR or not 1 <= day <= days_in_year(year):
        return False
    est = dt.timezone(dt.timedelta(hours=-5))
    return dt.datetime.now(tz=est) >= dt.datetime(year, 12, day, tzinfo=est)


def safe_request(method: str, url: str, check: bool = True, **kwargs: Any) -> requests.Response:
    """Provide a safe(r) wrapper for requests.request.

    Args:
        method (str): HTTP method for request ('GET', 'POST', etc).
        url (str): Target URL.
        check (bool): Calls raise_for_status() and wraps HTTP errors.
        **kwargs: Arbitrary keyword arguments. Passed directly to requests.request.

    Returns:
        Response: The HTTP response object.

    Raises:
        AdventApiError: Network error occurs or a bad status code.

    """
    global _last_request
    wait = _last_request + REQUEST_INTERVAL - time.monotonic()
    if wait > 0:
        time.sleep(wait)
    _last_request = time.monotonic()
    kwargs.setdefault("timeout", REQUEST_TIMEOUT)

    try:
        ui.out_debug(f"Sending {method.upper()} request to {url} . . .")
        response = requests.request(method, url, **kwargs)
        ui.out_debug(f"Response: {response.status_code}")
        if check:
            response.raise_for_status()
        return response

    except requests.exceptions.Timeout as e:
        ui.out_debug(f"Request timed out: {method.upper()} {url}")
        raise AdventApiError(f"Request timed out after {kwargs.get('timeout', '?')}s: {e}") from e

    except requests.exceptions.ConnectionError as e:
        ui.out_debug(f"Connection Failed: {method.upper()} {url}")
        raise AdventApiError(f"Failed to connect to {url}: {e}") from e

    except requests.exceptions.HTTPError as e:
        ui.out_debug(f"API Error: {method.upper()} {url}")
        raise AdventApiError(f"API returned error: {e}") from e

    except requests.exceptions.RequestException as e:
        ui.out_debug(f"Request Error: {method.upper()} {url}")
        raise AdventApiError(f"Unexpected request error: {e}") from e
