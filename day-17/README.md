# Day 17: reverse string

## 做法

从最后一个字符往前逐个拼出新字符串，得到原字符串的反转。写法上刻意不用切片 `s[::-1]`，把切片背后的遍历过程写明。

自测覆盖：空字符串、单字符、普通单词、含空格的字符串，以及中文字符串。

## 运行

```bash
python3 day-17/reverse_string.py
```

预期输出：

```
All tests passed.
reverse_string('hello'): olleh
```
