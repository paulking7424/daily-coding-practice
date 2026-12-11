"""Day 10: two sum.

Find two indices whose values add up to a target, in one pass with a
hash map of values already seen. Runs in O(n) time and O(n) space.
"""


def two_sum(values, target):
    """Return (i, j) with i < j and values[i] + values[j] == target.

    Return None when no such pair exists.
    """
    seen = {}
    for j, value in enumerate(values):
        need = target - value
        if need in seen:
            return (seen[need], j)
        seen[value] = j
    return None


def _self_test():
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 2, 4], 6) == (1, 2)
    assert two_sum([3, 3], 6) == (0, 1)
    assert two_sum([-1, -2, -3, -4, -5], -8) == (2, 4)
    assert two_sum([1, 2, 3], 7) is None
    assert two_sum([], 0) is None
    assert two_sum([5], 5) is None
    print("All tests passed.")
    print("Pair for 9:", two_sum([2, 7, 11, 15], 9))


if __name__ == "__main__":
    _self_test()
