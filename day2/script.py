#!/usr/bin/env python3


from enum import IntEnum
import sys
from collections import Counter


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


def total_distance(programs: list[str], max=False) -> list[int]:
    """Return the total distance the robot travels for each program.

    Args:
        programs (list[str]): Programs for the robot to follow, each a
            string of move commands.

    Returns:
        list[int]: Total distance traveled per program, in the same order as programs.
    """
    distances = []
    if max:
        programs = [rearrange_program(program) for program in programs]

    for program in programs:
        dist = calculate_distance("r", program[0])
        start = 0
        end = 1
        while end < len(program):
            dist += calculate_distance(program[start], program[end])
            start += 1
            end += 1
        distances.append(dist)
    return distances


def rearrange_program(program: str) -> str:
    """Rearrange given program to travel maximum distance.
    example: rybryb -> rrbbyy

    Args:
        program (str): program to rearrange

    Returns:
        str: maximum distance program
    """
    hist = Counter(program)
    return "".join(letter * hist[letter] for letter in "rvbgyo")


def main():
    filename = sys.argv[1]
    print(total_distance(list_programs(filename)))
    print(total_distance(list_programs(filename), True))


if __name__ == "__main__":
    main()
