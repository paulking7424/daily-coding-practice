"""Day 18: count vowels.

Count the vowels (a, e, i, o, u) in a string, ignoring case.
The letter y is not counted as a vowel here.
"""


def count_vowels(s):
    """Return how many vowels appear in s (case-insensitive)."""
    vowels = set("aeiou")
    total = 0
    for ch in s:
        if ch.lower() in vowels:
            total += 1
    return total


def _self_test():
    assert count_vowels("") == 0
    assert count_vowels("xyz") == 0
    assert count_vowels("hello") == 2
    assert count_vowels("AEIOU") == 5
    assert count_vowels("Programming") == 3
    print("All tests passed.")
    print("count_vowels('Programming'):", count_vowels("Programming"))


if __name__ == "__main__":
    _self_test()
