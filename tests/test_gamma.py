from calc import gamma


def test_clamp_inside():
    assert gamma.clamp(5, 0, 10) == 5


def test_clamp_low():
    assert gamma.clamp(-5, 0, 10) == 0


def test_clamp_high():
    assert gamma.clamp(50, 0, 10) == 10


def test_sign_pos():
    assert gamma.sign(3) == 1


def test_sign_neg():
    assert gamma.sign(-3) == -1


def test_sign_zero():
    assert gamma.sign(0) == 0
