# Day 20: word frequency counter

## 做法

用空白切分文本，每个词去掉首尾的常见标点并转小写，再用字典累计出现次数。处理后为空的词跳过。

自测覆盖：空文本、重复词计数、大小写与标点归一（Hello, hello! HELLO. 都算 hello），以及多词混合计数。

## 运行

```bash
python3 day-20/word_frequency.py
```

预期输出：

```
All tests passed.
word_frequency('the cat the'): {'the': 2, 'cat': 1}
```
