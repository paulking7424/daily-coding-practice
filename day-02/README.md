# Day 2: palindrome check

判断一个字符串正读反读是否相同（忽略大小写、空格和标点），并从一个小词表里挑出回文词。

## 做法

- 先清洗字符串：只保留字母和数字，全部转小写。
- 清洗后的字符串和它的反转逐字相同，就是回文；空字符串和单字符按定义算回文。
- `palindromes_in(words)` 对词表逐个调用 `is_palindrome`，收集回文词。

时间复杂度约为 O(n)：清洗和反转各扫一遍字符串，n 为字符串长度。

## 运行

```bash
python3 day-02/palindrome_check.py
```

预期输出：

```text
All tests passed.
Palindromes: ['racecar', 'level', 'madam']
```

文件内含少量 `assert` 自测，覆盖大小写、带标点的句子、数字回文、空字符串和非回文等情况。
