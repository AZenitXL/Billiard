"""Unfold the table as in Billiard’s Rebounds, slides 5–8."""

from fractions import Fraction
from math import gcd
from typing import NamedTuple


class Prediction(NamedTuple):
    vertical_rails: int
    horizontal_rails: int
    pocket: str

    @property
    def rebounds(self):
        return self.vertical_rails + self.horizontal_rails


def predict(m, n, a, b):
    """First corner from A for width m, height n and positive slope a/b."""
    if any(type(x) is not int or x <= 0 for x in (m, n, a, b)):
        raise ValueError("m, n, a and b must be positive integers")
    divisor = gcd(a * m, b * n)
    h, k = b * n // divisor, a * m // divisor
    pocket = {(1, 0): "B", (1, 1): "C", (0, 1): "D"}[h % 2, k % 2]
    return Prediction(h - 1, k - 1, pocket)


def _fold(distance, side):
    return side - abs(distance % (2 * side) - side)


def path(m, n, a, b):
    """Yield A, each rail contact and the first pocket in table coordinates."""
    predict(m, n, a, b)
    yield 0, 0
    # Compare successive crossing times in units of 1/(a*b).
    next_x, next_y = a * m, b * n
    while True:
        t = min(next_x, next_y)
        yield _fold(Fraction(t, a), m), _fold(Fraction(t, b), n)
        if next_x == next_y:
            return
        if t == next_x:
            next_x += a * m
        else:
            next_y += b * n
