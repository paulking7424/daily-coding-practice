"""Day 7: merge sort.

Sort a list by splitting it in half, sorting each half recursively, and
merging the two sorted halves. Runs in O(n log n) time and O(n) extra
space; the merge step keeps equal elements in their original order, so
the sort is stable.
"""


def merge_sort(values):
    """Return a new list with `values` sorted in ascending order."""
    items = list(values)
    if len(items) <= 1:
        return items
    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def _self_test():
    assert merge_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert merge_sort([1, 2, 3]) == [1, 2, 3]
    assert merge_sort([3, 2, 1]) == [1, 2, 3]
    assert merge_sort([]) == []
    assert merge_sort([42]) == [42]
    assert merge_sort([4, -1, 4, 0]) == [-1, 0, 4, 4]
    original = [3, 1, 2]
    assert merge_sort(original) == [1, 2, 3]
    assert original == [3, 1, 2]
    print("All tests passed.")
    print("Sorted:", merge_sort([5, 2, 9, 1, 7]))


if __name__ == "__main__":
    _self_test()
