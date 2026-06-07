import pytest
from app.operations import Operations


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (10, 5, 15),
        (-1, 1, 0),
    ]
)
def test_add(a, b, expected):
    assert Operations.add(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (10, 5, 5),
        (7, 2, 5),
        (-5, -5, 0),
    ]
)
def test_subtract(a, b, expected):
    assert Operations.subtract(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 6),
        (5, 5, 25),
        (-2, 4, -8),
    ]
)
def test_multiply(a, b, expected):
    assert Operations.multiply(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (10, 2, 5),
        (9, 3, 3),
        (-8, 2, -4),
    ]
)
def test_divide(a, b, expected):
    assert Operations.divide(a, b) == expected


def test_divide_by_zero():
    with pytest.raises(ValueError):
        Operations.divide(10, 0)