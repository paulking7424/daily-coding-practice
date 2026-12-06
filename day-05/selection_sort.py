"""Day 5: selection sort.

Sort a list by repeatedly finding the smallest element in the unsorted
suffix and swapping it into place at the front of that suffix. Runs in
O(n^2) time and O(1) extra space.
"""


def selection_sort(values):
    """Return a new list with `values` sorted in ascending order."""
    result = list(values)
    n = len(result)
    for start in range(n - 1):
        min_index = start
        for i in range(start + 1, n):
            if result[i] < result[min_index]:
                min_index = i
        if min_index != start:
            result[start], result[min_index] = result[min_index], result[start]
    return result


def _self_test():
    assert selection_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert selection_sort([1, 2, 3]) == [1, 2, 3]
    assert selection_sort([3, 2, 1]) == [1, 2, 3]
    assert selection_sort([]) == []
    assert selection_sort([42]) == [42]
    assert selection_sort([4, -1, 4, 0]) == [-1, 0, 4, 4]
    original = [3, 1, 2]
    assert selection_sort(original) == [1, 2, 3]
    assert original == [3, 1, 2]
    print("All tests passed.")
    print("Sorted:", selection_sort([5, 2, 9, 1, 7]))


if __name__ == "__main__":
    _self_test()
