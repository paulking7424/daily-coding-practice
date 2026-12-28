# Day 24: matrix transpose

## 做法

用列表推导式按列取元素：对每一列下标，把所有行的该列元素收集成新的一行。空矩阵直接返回空列表。

自测覆盖：空矩阵、2×3 矩阵转置为 3×2、单列矩阵转置为单行、1×1 矩阵。

## 运行

```bash
python3 day-24/matrix_transpose.py
```

预期输出：

```
All tests passed.
transpose([[1, 2, 3], [4, 5, 6]]): [[1, 4], [2, 5], [3, 6]]
```
