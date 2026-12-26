def concat(a, b):
    return (a or "") + (b or "")


def upper(s):
    return s.strip().upper()


def shout(s):
    return concat(upper(s), "!")
