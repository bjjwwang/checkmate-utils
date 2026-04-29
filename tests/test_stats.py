import pytest

from checkmate_utils.stats import mean


def test_mean_basic():
    assert mean([1, 2, 3, 4]) == 2.5


def test_mean_single():
    assert mean([42]) == 42


def test_mean_empty_raises():
    with pytest.raises(ValueError):
        mean([])


from checkmate_utils.stats import count_inversions


def test_count_inversions_sorted():
    assert count_inversions([1, 2, 3, 4]) == 0
