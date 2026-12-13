# Day 12: fibonacci memoization

## 做法

记忆化递归：函数仍写成 `F(n) = F(n-1) + F(n-2)` 的递归形式，但用 `functools.lru_cache` 把每个算过的结果缓存下来，重复子问题直接命中缓存，不再指数级重算。每个 `F(k)` 只真正计算一次，时间复杂度 O(n)，缓存占 O(n) 空间。与 Day 11 的迭代版结果一致，差别在写法：迭代省空间，记忆化保留递归结构、适合子问题重叠更复杂的场景。负数输入抛 `ValueError`；注意递归深度随 `n` 线性增长，`n` 很大时迭代版更稳。

自测覆盖：`F(0)`、`F(1)`、`F(10)`、`F(20)`、大数 `F(100)`、缓存确实命中（`cache_info().hits > 0`）、负数抛错。

## 运行

```bash
python3 day-12/fibonacci_memoization.py
```

预期输出：

```
All tests passed.
F(10): 55
```
