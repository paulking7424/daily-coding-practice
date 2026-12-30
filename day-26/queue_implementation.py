"""Day 26: queue implementation.

A first-in-first-out (FIFO) queue. A head index into a list avoids
the O(n) cost of pop(0); the list is compacted when the consumed
prefix grows large.
"""


class Queue:
    """A simple FIFO queue with amortized O(1) dequeue."""

    def __init__(self):
        self._items = []
        self._head = 0

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        item = self._items[self._head]
        self._head += 1
        if self._head > 32 and self._head * 2 >= len(self._items):
            self._items = self._items[self._head:]
            self._head = 0
        return item

    def peek(self):
        if self.is_empty():
            raise IndexError("peek at empty queue")
        return self._items[self._head]

    def is_empty(self):
        return self._head >= len(self._items)

    def size(self):
        return len(self._items) - self._head


def _self_test():
    q = Queue()
    assert q.is_empty() and q.size() == 0
    q.enqueue(1); q.enqueue(2); q.enqueue(3)
    assert q.size() == 3 and q.peek() == 1
    assert q.dequeue() == 1 and q.dequeue() == 2
    q.enqueue(4)
    assert q.dequeue() == 3 and q.dequeue() == 4 and q.is_empty()
    try:
        q.dequeue()
        raise AssertionError("expected IndexError")
    except IndexError:
        pass
    print("All tests passed.")
    q.enqueue("a"); q.enqueue("b")
    print("queue after enqueue a, b -> peek:", q.peek(), "size:", q.size())


if __name__ == "__main__":
    _self_test()
