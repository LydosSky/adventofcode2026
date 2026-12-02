#!/usr/bin/env python3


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
