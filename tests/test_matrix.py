import pytest

from matrices.transpose import transpose


def test_transpose_rectangular_matrix():
    assert transpose([[1, 2, 3], [4, 5, 6]]) == [
        [1, 4],
        [2, 5],
        [3, 6],
    ]


def test_transpose_empty_matrix():
    assert transpose([]) == []


def test_rejects_ragged_matrix():
    with pytest.raises(ValueError):
        transpose([[1, 2], [3]])
