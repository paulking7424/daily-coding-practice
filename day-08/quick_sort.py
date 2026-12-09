"""Day 8: quick sort.

Sort a list by picking a pivot, partitioning the other elements into
those below the pivot and those at or above it, and sorting each part
recursively. Runs in O(n log n) time on average and O(n^2) in the worst
case; choosing the middle element as pivot avoids the worst case on
already sorted input.
"""


def quick_sort(values):
    """Return a new list with `values` sorted in ascending order."""
    items = list(values)
    if len(items) <= 1:
        return items
    pivot = items[len(items) // 2]
    lower = [x for x in items if x < pivot]
    equal = [x for x in items if x == pivot]
    upper = [x for x in items if x > pivot]
    return quick_sort(lower) + equal + quick_sort(upper)


def _self_test():
    assert quick_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert quick_sort([1, 2, 3]) == [1, 2, 3]
    assert quick_sort([3, 2, 1]) == [1, 2, 3]
    assert quick_sort([]) == []
    assert quick_sort([42]) == [42]
    assert quick_sort([4, -1, 4, 0]) == [-1, 0, 4, 4]
    original = [3, 1, 2]
    assert quick_sort(original) == [1, 2, 3]
    assert original == [3, 1, 2]
    print("All tests passed.")
    print("Sorted:", quick_sort([5, 2, 9, 1, 7]))


if __name__ == "__main__":
    _self_test()
