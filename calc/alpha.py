def add(a, b):
    return a + b


def mul(a, b):
    return a * b


def scaled(x):
    return mul(x, 2)


def total(xs):
    out = 0
    for x in xs:
        out = add(out, x)
    return out
