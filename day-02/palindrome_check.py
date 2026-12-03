"""Day 2: palindrome check.

Check whether a string reads the same forwards and backwards,
ignoring case, spaces and punctuation, then pick the palindromes
out of a small word list.
"""


def normalize(text: str) -> str:
    """Keep only letters and digits, lowercased."""
    return "".join(ch.lower() for ch in text if ch.isalnum())


def is_palindrome(text: str) -> bool:
    """Return True if text is a palindrome after normalization."""
    cleaned = normalize(text)
    return cleaned == cleaned[::-1]


def palindromes_in(words: list[str]) -> list[str]:
    """Return the words from the list that are palindromes."""
    return [word for word in words if is_palindrome(word)]


def run_tests() -> None:
    assert is_palindrome("racecar")
    assert is_palindrome("RaceCar")
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert is_palindrome("12321")
    assert is_palindrome("")
    assert is_palindrome("a")
    assert not is_palindrome("hello")
    assert not is_palindrome("ab")
    assert not is_palindrome("1231")
    assert palindromes_in(["racecar", "hello", "level", "world", "madam"]) == [
        "racecar",
        "level",
        "madam",
    ]
    assert palindromes_in([]) == []


if __name__ == "__main__":
    run_tests()
    print("All tests passed.")
    print(
        "Palindromes:",
        palindromes_in(["racecar", "hello", "level", "world", "madam"]),
    )
