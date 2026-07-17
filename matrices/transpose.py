"""Matrix transformation algorithms."""

from typing import TypeVar


T = TypeVar("T")


def transpose(matrix: list[list[T]]) -> list[list[T]]:
    """Return a transposed rectangular matrix.

    Time complexity: O(rows * columns).
    """
    if not matrix:
        return []

    width = len(matrix[0])
    if any(len(row) != width for row in matrix):
        raise ValueError("Matrix must be rectangular")

    return [list(row) for row in zip(*matrix)]
