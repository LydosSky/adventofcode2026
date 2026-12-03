#!/usr/bin/env python3

from enum import Enum


class Waypoint(Enum):
    r = 1
    o = 2
    y = 3
    g = 4
    b = 5
    v = 6


def list_programs(filename: str) -> list[str]:
    """Return list of programs to follow from filename.

    Args:
        filename (str): Path to text file containing programs.

    Returns:
        list[str]: list of programs.

    Raises:
        FileNotFoundError: file not exist.
    """
    try:
        with open(filename) as f:
            return [line for line in f.read().split()]
    except Exception:
        raise FileNotFoundError
