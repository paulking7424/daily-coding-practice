# Day 22: remove duplicates preserve order

## 做法

用集合记录已经出现过的值，遍历时只把第一次见到的值加入结果列表。这样既去掉重复，又保持原有相对顺序。元素需要可哈希。

自测覆盖：空列表、数字去重、字符串去重，以及全部相同元素只留一个。

## 运行

```bash
python3 day-22/remove_duplicates.py
```

预期输出：

```
All tests passed.
remove_duplicates([1, 2, 2, 3, 1]): [1, 2, 3]
```
