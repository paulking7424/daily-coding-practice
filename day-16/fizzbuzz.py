"""Day 16: fizzbuzz.

Classic FizzBuzz: for 1..n, print "FizzBuzz" for multiples of 15,
"Fizz" for multiples of 3, "Buzz" for multiples of 5, otherwise the
number itself. Check the combined case first, or multiples of 15
would be caught by the single rules.
"""


def fizzbuzz(n):
    """Return the FizzBuzz sequence for 1..n as a list of strings."""
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result


def _self_test():
    assert fizzbuzz(0) == []
    assert fizzbuzz(1) == ["1"]
    assert fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
    seq = fizzbuzz(15)
    assert len(seq) == 15
    assert seq[2] == "Fizz"
    assert seq[4] == "Buzz"
    assert seq[14] == "FizzBuzz"
    print("All tests passed.")
    print("fizzbuzz(15):", fizzbuzz(15))


if __name__ == "__main__":
    _self_test()
