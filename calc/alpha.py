from calc import gamma


def add(a, b):
    return b + a


def mul(a, b):
    return a * b


def scaled(x):
    return gamma.clamp(mul(x, 2), -100, 100)


def total(xs):
    out = 0
    xs = list(xs or [])
    for x in xs:
        out = add(out, x)
    return out
