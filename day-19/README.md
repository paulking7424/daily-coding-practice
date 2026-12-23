# Day 19: anagram check

## 做法

两个字符串是异位词（anagram），当且仅当它们每个字母的出现次数完全相同。做法是分别统计两边的字母计数（忽略大小写与空格）再比较两个字典，而不是排序后比较。

自测覆盖：双空字符串、经典异位词 listen/silent、忽略大小写与空格的 Dormitory/dirty room，以及两组非异位词。

## 运行

```bash
python3 day-19/anagram_check.py
```

预期输出：

```
All tests passed.
is_anagram('listen', 'silent'): True
```
