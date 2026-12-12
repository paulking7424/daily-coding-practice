"""Day 11: fibonacci iterative.

Compute the n-th Fibonacci number with a loop that keeps only the
last two values. Runs in O(n) time and O(1) extra space.
"""


def fibonacci(n):
    """Return the n-th Fibonacci number, with F(0) = 0 and F(1) = 1."""
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def _self_test():
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(2) == 1
    assert fibonacci(3) == 2
    assert fibonacci(10) == 55
    assert fibonacci(20) == 6765
    assert fibonacci(50) == 12586269025
    try:
        fibonacci(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("negative n should raise ValueError")
    print("All tests passed.")
    print("F(10):", fibonacci(10))


if __name__ == "__main__":
    _self_test()
