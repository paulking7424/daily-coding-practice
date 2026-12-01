"""Day 1: prime check.

Check whether a number is prime with trial division up to its square root,
then list all primes up to a small limit.
"""

from math import isqrt


def is_prime(n: int) -> bool:
    """Return True if n is a prime number."""
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False
    for divisor in range(3, isqrt(n) + 1, 2):
        if n % divisor == 0:
            return False
    return True


def primes_up_to(limit: int) -> list[int]:
    """Return every prime number up to and including limit."""
    return [n for n in range(2, limit + 1) if is_prime(n)]


def run_tests() -> None:
    assert is_prime(2)
    assert is_prime(3)
    assert is_prime(97)
    assert not is_prime(1)
    assert not is_prime(0)
    assert not is_prime(-5)
    assert not is_prime(91)  # 91 = 7 * 13
    assert primes_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]
    assert primes_up_to(1) == []


if __name__ == "__main__":
    run_tests()
    print("All tests passed.")
    print("Primes up to 50:", primes_up_to(50))
