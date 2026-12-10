"""Day 9: linear search.

Find a target value by scanning the list from left to right and
returning the index of the first match, or -1 when the target is
absent. Runs in O(n) time and O(1) extra space, and works on unsorted
input where binary search cannot be used.
"""


def linear_search(values, target):
    """Return the index of the first occurrence of `target`, or -1."""
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1


def _self_test():
    assert linear_search([5, 2, 9, 1, 7], 9) == 2
    assert linear_search([5, 2, 9, 1, 7], 5) == 0
    assert linear_search([5, 2, 9, 1, 7], 7) == 4
    assert linear_search([5, 2, 9, 1, 7], 3) == -1
    assert linear_search([], 1) == -1
    assert linear_search([4, 4, 4], 4) == 0
    assert linear_search([-1, 0, 4], -1) == 0
    print("All tests passed.")
    print("Index of 9:", linear_search([5, 2, 9, 1, 7], 9))


if __name__ == "__main__":
    _self_test()
