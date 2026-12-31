# Day 27: deque operations

## 做法

用 collections.deque 演示两端操作：appendleft/append 两端添加、popleft/pop 两端移除、rotate 旋转、extendleft 逆序批量加左端。rotate_left 先复制再旋转，不改动原 deque。

自测覆盖：两端增删、旋转（含超过长度的 k）、原 deque 不被改动、空 deque 摘要、extendleft 的逆序效果。

## 运行

```bash
python3 day-27/deque_operations.py
```

预期输出：

```
All tests passed.
deque after extendleft([0, -1]): [-1, 0, 2, 3, 4]
```
