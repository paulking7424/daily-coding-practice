# Day 26: queue implementation

## 做法

用列表加头下标实现队列：enqueue 在末尾 append，dequeue 只移动头下标（均摊 O(1)），避免 pop(0) 的 O(n) 搬移；已消费前缀过长时切片压缩。空队列 dequeue/peek 抛 IndexError。

自测覆盖：空队列状态、FIFO 出队顺序、出队后继续入队、空队列 dequeue 抛错。

## 运行

```bash
python3 day-26/queue_implementation.py
```

预期输出：

```
All tests passed.
queue after enqueue a, b -> peek: a size: 2
```
