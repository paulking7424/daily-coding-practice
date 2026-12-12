# Day 11: fibonacci iterative

## 做法

迭代版斐波那契：只保留相邻两个值 `a`、`b`（初始 `F(0)=0`、`F(1)=1`），每轮把 `(a, b)` 更新为 `(b, a + b)`，循环 `n` 次后 `a` 就是 `F(n)`。不递归、不建表，时间复杂度 O(n)，额外空间 O(1)；Python 大整数自动扩容，`F(50)` 这类结果也精确。负数输入直接抛 `ValueError`，不给无意义结果。

自测覆盖：`F(0)`、`F(1)`、小下标、中等下标 `F(10)`/`F(20)`、大数 `F(50)`、负数抛错。

## 运行

```bash
python3 day-11/fibonacci_iterative.py
```

预期输出：

```
All tests passed.
F(10): 55
```
