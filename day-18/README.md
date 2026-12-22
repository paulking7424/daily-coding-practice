# Day 18: count vowels

## 做法

逐字扫描字符串，把每个字符转小写后判断是否在元音集合 `aeiou` 中，是则计数加一。字母 y 不算元音。

自测覆盖：空字符串、无元音字符串、小写单词、全大写元音，以及混合大小写的单词。

## 运行

```bash
python3 day-18/count_vowels.py
```

预期输出：

```
All tests passed.
count_vowels('Programming'): 3
```
