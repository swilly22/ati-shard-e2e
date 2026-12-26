import pytest

from calc import alpha

pytestmark = pytest.mark.alpha


def test_add():
    assert alpha.add(1, 2) == 3


def test_add_neg():
    assert alpha.add(-1, -2) == -3


def test_mul():
    assert alpha.mul(3, 4) == 12


def test_scaled():
    assert alpha.scaled(5) == 10


def test_scaled_zero():
    assert alpha.scaled(0) == 0


def test_total():
    assert alpha.total([1, 2, 3]) == 6


def test_total_empty():
    assert alpha.total([]) == 0
