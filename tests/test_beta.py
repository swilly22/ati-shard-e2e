import pytest

from calc import beta

pytestmark = pytest.mark.beta


def test_concat():
    assert beta.concat("a", "b") == "ab"


def test_concat_empty():
    assert beta.concat("", "") == ""


def test_upper():
    assert beta.upper("ab") == "AB"


def test_upper_mixed():
    assert beta.upper("aB") == "AB"


def test_shout():
    assert beta.shout("hi") == "HI!"


@pytest.mark.parametrize("s", ["x", "yz"])
def test_shout_cases(s):
    assert beta.shout(s).endswith("!")
