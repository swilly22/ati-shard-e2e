from calc import gamma


def add(a, b):
    return a + b


def mul(a, b):
    return a * b


def scaled(x):
    return gamma.clamp(mul(x, 2), -100, 100)


def total(xs):
    out = 0
    for x in xs:
        out = add(out, x)
    return out
