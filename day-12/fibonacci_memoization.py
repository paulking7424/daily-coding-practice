"""Day 12: fibonacci memoization.

Compute Fibonacci numbers by recursion with a cache, so each value
is computed once. Runs in O(n) time and O(n) space.
"""

from functools import lru_cache


@lru_cache(maxsize=None)
def fibonacci(n):
    """Return the n-th Fibonacci number, with F(0) = 0 and F(1) = 1."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def _self_test():
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(2) == 1
    assert fibonacci(10) == 55
    assert fibonacci(20) == 6765
    assert fibonacci(100) == 354224848179261915075
    info = fibonacci.cache_info()
    assert info.hits > 0  # repeated subcalls were served from cache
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
