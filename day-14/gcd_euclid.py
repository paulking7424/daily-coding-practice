"""Day 14: gcd euclid.

Greatest common divisor by Euclid's algorithm: gcd(a, b) equals
gcd(b, a mod b), repeated until the remainder is 0. Runs in
O(log(min(a, b))) steps, far faster than testing every divisor.
"""


def gcd(a, b):
    """Return the greatest common divisor of a and b (always >= 0)."""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def _self_test():
    assert gcd(12, 18) == 6
    assert gcd(18, 12) == 6
    assert gcd(7, 5) == 1
    assert gcd(100, 10) == 10
    assert gcd(0, 5) == 5
    assert gcd(5, 0) == 5
    assert gcd(0, 0) == 0
    assert gcd(-12, 18) == 6
    print("All tests passed.")
    print("gcd(12, 18):", gcd(12, 18))


if __name__ == "__main__":
    _self_test()
