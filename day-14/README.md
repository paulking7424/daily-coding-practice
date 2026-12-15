# Day 14: gcd euclid

## 做法

用欧几里得算法（辗转相除法）求最大公约数：`gcd(a, b) = gcd(b, a mod b)`，反复取余直到余数为 0，此时的除数就是最大公约数。先取绝对值保证结果非负；`gcd(0, 5)` 直接得到 5，`gcd(0, 0)` 约定为 0。时间复杂度 O(log(min(a, b)))，比逐个试除快得多。

自测覆盖：普通互换顺序、互质、整除、含 0、含负数。

## 运行

```bash
python3 day-14/gcd_euclid.py
```

预期输出：

```
All tests passed.
gcd(12, 18): 6
```
