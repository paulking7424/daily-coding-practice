"""Day 17: reverse string.

Reverse a string by walking it from the last character to the first
and building the result one character at a time. This spells out what
slicing (s[::-1]) does under the hood.
"""


def reverse_string(s):
    """Return s with its characters in reverse order."""
    result = ""
    for i in range(len(s) - 1, -1, -1):
        result += s[i]
    return result


def _self_test():
    assert reverse_string("") == ""
    assert reverse_string("a") == "a"
    assert reverse_string("hello") == "olleh"
    assert reverse_string("ab cd") == "dc ba"
    assert reverse_string("中文") == "文中"
    print("All tests passed.")
    print("reverse_string('hello'):", reverse_string("hello"))


if __name__ == "__main__":
    _self_test()
