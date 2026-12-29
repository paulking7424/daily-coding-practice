"""Day 25: stack implementation.

A last-in-first-out (LIFO) stack backed by a Python list.
push/pop/peek are all O(1).
"""


class Stack:
    """A simple LIFO stack."""

    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek at empty stack")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


def _self_test():
    s = Stack()
    assert s.is_empty() and s.size() == 0
    s.push(1); s.push(2); s.push(3)
    assert s.size() == 3 and s.peek() == 3
    assert s.pop() == 3 and s.pop() == 2
    assert s.peek() == 1 and not s.is_empty()
    assert s.pop() == 1 and s.is_empty()
    try:
        s.pop()
        raise AssertionError("expected IndexError")
    except IndexError:
        pass
    print("All tests passed.")
    s.push("a"); s.push("b")
    print("stack after push a, b -> peek:", s.peek(), "size:", s.size())


if __name__ == "__main__":
    _self_test()
