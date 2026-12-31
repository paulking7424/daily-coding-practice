"""Day 27: deque operations.

Everyday operations on collections.deque: adding and removing at
both ends, rotating, and counting. A deque gives O(1) operations
at both ends, unlike a list.
"""

from collections import deque


def build_deque(items):
    """Return a deque holding items in order."""
    return deque(items)


def rotate_left(d, k):
    """Return a new deque rotated left by k positions."""
    result = deque(d)
    if result:
        result.rotate(-(k % len(result)))
    return result


def ends_summary(d):
    """Return (leftmost, rightmost, length) without mutating d."""
    if not d:
        return (None, None, 0)
    return (d[0], d[-1], len(d))


def _self_test():
    d = build_deque([2, 3, 4])
    d.appendleft(1); d.append(5)
    assert list(d) == [1, 2, 3, 4, 5]
    assert d.popleft() == 1 and d.pop() == 5
    assert list(d) == [2, 3, 4]
    assert list(rotate_left(d, 1)) == [3, 4, 2]
    assert list(rotate_left(d, 4)) == [3, 4, 2]
    assert list(d) == [2, 3, 4]  # rotate_left does not mutate
    assert ends_summary(d) == (2, 4, 3)
    assert ends_summary(deque()) == (None, None, 0)
    d.extendleft([0, -1])
    assert list(d) == [-1, 0, 2, 3, 4]
    print("All tests passed.")
    print("deque after extendleft([0, -1]):", list(d))


if __name__ == "__main__":
    _self_test()
