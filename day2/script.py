#!/usr/bin/env python3


from enum import IntEnum
import sys


class Waypoint(IntEnum):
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


def calculate_distance(start: str, end: str) -> int:
    """Return distance between to Waypoints.

    Args:
        start (str): starting waypoint.
        end   (str): finishing waypoint.

    Returns:
        Distance between two waypoints.
    """
    dist: int = Waypoint[end] - Waypoint[start]
    return dist + 6 if dist <= 0 else dist


def main():
    filename = sys.argv[1]
    print(list_programs(filename))


if __name__ == "__main__":
    main()
