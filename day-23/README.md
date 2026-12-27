# Day 23: flatten nested list

## 做法

递归展开嵌套列表：遇到列表就递归展开并把结果接进输出，遇到非列表值就直接加入。只展开列表，字符串等其他值都按原子处理，顺序保持从左到右。

自测覆盖：空列表、三层嵌套、只有空列表的嵌套，以及字符串原子。

## 运行

```bash
python3 day-23/flatten_nested_list.py
```

预期输出：

```
All tests passed.
flatten([1, [2, [3, 4]], 5]): [1, 2, 3, 4, 5]
```
