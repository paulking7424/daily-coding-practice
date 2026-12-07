"""Day 6: insertion sort.

Sort a list by building a sorted prefix one element at a time: take the
next value and shift larger elements right until it can be inserted in
place. Runs in O(n^2) time in the worst case and O(1) extra space; it is
fast on nearly sorted input.
"""


def insertion_sort(values):
    """Return a new list with `values` sorted in ascending order."""
    result = list(values)
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


def _self_test():
    assert insertion_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert insertion_sort([1, 2, 3]) == [1, 2, 3]
    assert insertion_sort([3, 2, 1]) == [1, 2, 3]
    assert insertion_sort([]) == []
    assert insertion_sort([42]) == [42]
    assert insertion_sort([4, -1, 4, 0]) == [-1, 0, 4, 4]
    original = [3, 1, 2]
    assert insertion_sort(original) == [1, 2, 3]
    assert original == [3, 1, 2]
    print("All tests passed.")
    print("Sorted:", insertion_sort([5, 2, 9, 1, 7]))


if __name__ == "__main__":
    _self_test()
