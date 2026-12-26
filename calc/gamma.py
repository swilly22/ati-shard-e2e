def clamp(x, lo, hi):
    return max(lo, min(hi, x))


def sign(x):
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0
