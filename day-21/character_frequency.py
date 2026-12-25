"""Day 21: character frequency.

Count how many times each character appears in a string. Characters
are counted exactly as given (case-sensitive), including spaces.
"""


def char_frequency(s):
    """Return a dict of character -> count for s."""
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    return counts


def _self_test():
    assert char_frequency("") == {}
    assert char_frequency("a") == {"a": 1}
    assert char_frequency("banana") == {"b": 1, "a": 3, "n": 2}
    assert char_frequency("aA a") == {"a": 2, "A": 1, " ": 1}
    print("All tests passed.")
    print("char_frequency('banana'):", char_frequency("banana"))


if __name__ == "__main__":
    _self_test()
