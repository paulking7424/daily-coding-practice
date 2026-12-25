# Day 21: character frequency

## 做法

逐字扫描字符串，用字典累计每个字符的出现次数。字符按原样计数（区分大小写，空格也算一个字符）。

自测覆盖：空字符串、单字符、banana 的经典计数，以及大小写与空格混合的情况。

## 运行

```bash
python3 day-21/character_frequency.py
```

预期输出：

```
All tests passed.
char_frequency('banana'): {'b': 1, 'a': 3, 'n': 2}
```
