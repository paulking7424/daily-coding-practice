"""Day 19: anagram check.

Two strings are anagrams when they use exactly the same letters the
same number of times. Case and spaces are ignored, so "Dormitory"
and "dirty room" count as anagrams. The check tallies letter counts
in a dict instead of sorting.
"""


def _letter_counts(s):
    counts = {}
    for ch in s.lower():
        if ch == " ":
            continue
        counts[ch] = counts.get(ch, 0) + 1
    return counts


def is_anagram(a, b):
    """Return True when a and b are anagrams of each other."""
    return _letter_counts(a) == _letter_counts(b)


def _self_test():
    assert is_anagram("", "") is True
    assert is_anagram("listen", "silent") is True
    assert is_anagram("Dormitory", "dirty room") is True
    assert is_anagram("hello", "world") is False
    assert is_anagram("aab", "abb") is False
    print("All tests passed.")
    print("is_anagram('listen', 'silent'):", is_anagram("listen", "silent"))


if __name__ == "__main__":
    _self_test()
