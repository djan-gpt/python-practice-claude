import pytest
from stats import average


def test_average_simple_list():
    assert average([1, 2, 3]) == 2


def test_average_one_number_list():
    assert average([5]) == 5


def test_average_negative_simple_list():
    assert average([-1, -2, -3]) == -2


def test_average_null_simple_list():
    with pytest.raises(ValueError):
        average([])