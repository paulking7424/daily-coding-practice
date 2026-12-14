# Day 13: factorial recursion

## 做法

用递归计算阶乘：`factorial(0) = 1` 是终止条件，`n > 0` 时 `factorial(n) = n * factorial(n - 1)`，把问题逐层缩小到终止条件再逐层乘回去。负数没有阶乘定义，抛出 `ValueError`。递归深度随 n 线性增长，这里是教学版写法，适合小输入。

自测覆盖：0、1、5、10 的阶乘值，以及负数应抛错。

## 运行

```bash
python3 day-13/factorial_recursion.py
```

预期输出：

```
All tests passed.
factorial(5): 120
```
