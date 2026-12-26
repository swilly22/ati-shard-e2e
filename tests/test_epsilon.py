from calc import gamma


def test_sign_of_negation():
    assert gamma.sign(-(2)) == -1
