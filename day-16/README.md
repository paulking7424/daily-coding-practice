# Day 16: fizzbuzz

## 做法

经典 FizzBuzz：对 1..n 的每个数，能被 15 整除输出 `FizzBuzz`，能被 3 整除输出 `Fizz`，能被 5 整除输出 `Buzz`，否则输出数字本身。关键是先判断 15 的倍数，否则会被 3 或 5 的单一规则先截走。函数返回字符串列表，方便自测逐项核对。

自测覆盖：n=0 的空列表、n=1、n=5 的完整序列，以及 n=15 时第 3、5、15 项的取值。

## 运行

```bash
python3 day-16/fizzbuzz.py
```

预期输出：

```
All tests passed.
fizzbuzz(15): ['1', '2', 'Fizz', '4', 'Buzz', 'Fizz', '7', '8', 'Fizz', 'Buzz', '11', 'Fizz', '13', '14', 'FizzBuzz']
```
