"""Day 13: factorial recursion.

Compute n! with plain recursion: factorial(0) is 1, and for n > 0,
factorial(n) = n * factorial(n - 1). Recursion depth grows with n, so
this is a teaching version for small inputs, not a big-number tool.
"""


def factorial(n):
    """Return n! for a non-negative integer n."""
    if n < 0:
        raise ValueError("factorial is not defined for negative numbers")
    if n == 0:
        return 1
    return n * factorial(n - 1)


def _self_test():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120
    assert factorial(10) == 3628800
    try:
        factorial(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("factorial(-1) should raise ValueError")
    print("All tests passed.")
    print("factorial(5):", factorial(5))


if __name__ == "__main__":
    _self_test()
