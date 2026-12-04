"""Day 3: binary search.

Search a sorted list for a target value by repeatedly halving the
candidate range. Runs in O(log n) time and O(1) extra space.
"""


def binary_search(values, target):
    """Return the index of target in sorted `values`, or -1 if absent."""
    lo = 0
    hi = len(values) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def _self_test():
    nums = [1, 3, 5, 7, 9, 11, 13]
    assert binary_search(nums, 1) == 0
    assert binary_search(nums, 7) == 3
    assert binary_search(nums, 13) == 6
    assert binary_search(nums, 4) == -1
    assert binary_search(nums, 0) == -1
    assert binary_search(nums, 99) == -1
    assert binary_search([], 5) == -1
    assert binary_search([42], 42) == 0
    assert binary_search([42], 7) == -1
    print("All tests passed.")
    print("Index of 9:", binary_search(nums, 9))


if __name__ == "__main__":
    _self_test()
