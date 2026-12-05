"""Day 4: bubble sort.

Sort a list by repeatedly swapping adjacent elements that are out of
order, so the largest remaining value "bubbles up" to the end on each
pass. Runs in O(n^2) time in the worst case and O(1) extra space.
"""


def bubble_sort(values):
    """Return a new list with `values` sorted in ascending order."""
    result = list(values)
    n = len(result)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break
    return result


def _self_test():
    assert bubble_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert bubble_sort([1, 2, 3]) == [1, 2, 3]
    assert bubble_sort([3, 2, 1]) == [1, 2, 3]
    assert bubble_sort([]) == []
    assert bubble_sort([42]) == [42]
    assert bubble_sort([4, -1, 4, 0]) == [-1, 0, 4, 4]
    original = [3, 1, 2]
    assert bubble_sort(original) == [1, 2, 3]
    assert original == [3, 1, 2]
    print("All tests passed.")
    print("Sorted:", bubble_sort([5, 2, 9, 1, 7]))


if __name__ == "__main__":
    _self_test()
