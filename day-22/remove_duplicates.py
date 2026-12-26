"""Day 22: remove duplicates preserve order.

Drop repeated values from a sequence while keeping the first
occurrence of each, so the relative order of the survivors matches
the original. A set remembers what has been seen; the items must
therefore be hashable.
"""


def remove_duplicates(seq):
    """Return a list with duplicates removed, order preserved."""
    seen = set()
    result = []
    for item in seq:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def _self_test():
    assert remove_duplicates([]) == []
    assert remove_duplicates([1, 2, 2, 3, 1]) == [1, 2, 3]
    assert remove_duplicates(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]
    assert remove_duplicates([7, 7, 7]) == [7]
    print("All tests passed.")
    print(
        "remove_duplicates([1, 2, 2, 3, 1]):",
        remove_duplicates([1, 2, 2, 3, 1]),
    )


if __name__ == "__main__":
    _self_test()
