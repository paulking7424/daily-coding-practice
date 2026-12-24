"""Day 20: word frequency counter.

Split a text into words, lowercase them, strip simple punctuation
from the edges, and count how often each word appears. The result
is a dict mapping each word to its count.
"""

_PUNCT = ".,!?;:\"'()[]{}"


def word_frequency(text):
    """Return a dict of word -> count for the words in text."""
    counts = {}
    for raw in text.split():
        word = raw.strip(_PUNCT).lower()
        if not word:
            continue
        counts[word] = counts.get(word, 0) + 1
    return counts


def _self_test():
    assert word_frequency("") == {}
    assert word_frequency("the cat the") == {"the": 2, "cat": 1}
    assert word_frequency("Hello, hello! HELLO.") == {"hello": 3}
    assert word_frequency("a b a c b a") == {"a": 3, "b": 2, "c": 1}
    print("All tests passed.")
    print(
        "word_frequency('the cat the'):",
        word_frequency("the cat the"),
    )


if __name__ == "__main__":
    _self_test()
