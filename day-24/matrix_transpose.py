"""Day 24: matrix transpose.

Transpose a rectangular matrix: rows become columns and columns
become rows. The input is a list of equal-length lists.
"""


def transpose(matrix):
    """Return the transpose of a rectangular matrix."""
    if not matrix:
        return []
    return [[row[col] for row in matrix] for col in range(len(matrix[0]))]


def _self_test():
    assert transpose([]) == []
    assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    assert transpose([[1], [2], [3]]) == [[1, 2, 3]]
    assert transpose([[7]]) == [[7]]
    print("All tests passed.")
    print("transpose([[1, 2, 3], [4, 5, 6]]):", transpose([[1, 2, 3], [4, 5, 6]]))


if __name__ == "__main__":
    _self_test()
