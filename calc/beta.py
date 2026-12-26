def concat(a, b):
    return (a or "") + (b or "")


def upper(s):
    return (s or "").strip().upper()


def shout(s):
    return concat(upper(s), "!")
