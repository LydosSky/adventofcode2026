#!/usr/bin/env python3

import sys
from functools import reduce


def list_ids(filename: str) -> list[int]:
    """Return a list of ids from the filename.

    Args:
        filename (str): Path to a text file containing one id per line.

    Returns:
        list[int]: list of ids.

    Raises:
        FileNotFoundError: when file not found
    """
    try:
        with open(filename) as f:
            return [int(line) for line in f.read().split()]
    except Exception:
        raise FileNotFoundError


def create_histogram(ids: list[int]) -> dict[int, int]:
    """Create a histogram from list of ids.

    Args:
        ids (list[int]): ids to be counted.

    Returns:
        dict[int, int]: Maps each id to its number of occurences.
            Empty if ids is empty.
    """
    histogram: dict[int, int] = {}
    for i in ids:
        histogram[i] = histogram.get(i, 0) + 1
    return histogram


def main():
    filename = sys.argv[1]
    histogram = create_histogram(list_ids(filename))
    sorted_ids: list[int] = sorted(histogram, key=histogram.get, reverse=True)
    printf("Top three %d", reduce(lambda prev, curr: prev * curr, sorted_ids[:3]))
    printf("Bottom three %d", reduce(lambda prev, curr: prev * curr, sorted_ids[-3:]))


if __name__ == "__main__":
    main()
