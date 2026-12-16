"""Day 15: lcm.

Least common multiple via the gcd identity:
lcm(a, b) = |a * b| / gcd(a, b). Dividing before multiplying
(a // gcd * b) keeps intermediate values small. lcm with 0 is 0.
"""


def _gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    """Return the least common multiple of a and b (always >= 0)."""
    if a == 0 or b == 0:
        return 0
    return abs(a // _gcd(a, b) * b)


def _self_test():
    assert lcm(4, 6) == 12
    assert lcm(6, 4) == 12
    assert lcm(7, 5) == 35
    assert lcm(12, 18) == 36
    assert lcm(10, 10) == 10
    assert lcm(0, 5) == 0
    assert lcm(5, 0) == 0
    assert lcm(-4, 6) == 12
    print("All tests passed.")
    print("lcm(4, 6):", lcm(4, 6))


if __name__ == "__main__":
    _self_test()
