"""Day 23: flatten nested list.

Flatten a list of lists (nested to any depth) into a single flat
list, preserving left-to-right order. Only lists are opened up;
every other value, including strings, is treated as an atom.
"""


def flatten(nested):
    """Return a flat list of the atoms in nested, in order."""
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def _self_test():
    assert flatten([]) == []
    assert flatten([1, [2, [3, 4]], 5]) == [1, 2, 3, 4, 5]
    assert flatten([[[]]]) == []
    assert flatten(["a", ["b", ["c"]]]) == ["a", "b", "c"]
    print("All tests passed.")
    print("flatten([1, [2, [3, 4]], 5]):", flatten([1, [2, [3, 4]], 5]))


if __name__ == "__main__":
    _self_test()
