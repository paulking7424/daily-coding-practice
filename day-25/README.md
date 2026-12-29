# Day 25: stack implementation

## 做法

用 Python 列表做底层存储：push 在末尾 append、pop 从末尾弹出、peek 看末尾元素，三者都是 O(1)。空栈 pop/peek 抛 IndexError。

自测覆盖：空栈状态、多次 push/pop 的 LIFO 顺序、peek 不移除元素、空栈 pop 抛错。

## 运行

```bash
python3 day-25/stack_implementation.py
```

预期输出：

```
All tests passed.
stack after push a, b -> peek: b size: 2
```
