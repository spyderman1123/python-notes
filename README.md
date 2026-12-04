# Python 学习笔记

从零转行 Python 的学习记录。每个目录对应一个主题，代码都是可以直接运行的，不是复制粘贴的答案。

## 目录

| 目录 | 主题 | 关键点 |
| --- | --- | --- |
| `01_basics/` | 装饰器与拷贝语义 | `functools.wraps`、带参装饰器、浅拷贝 / 深拷贝的边界 |
| `02_oop/` | 面向对象进阶 | `property`、`__slots__`、魔术方法、MRO |
| `03_concurrency/` | 并发 | `threading`、GIL、竞态条件与锁 |
| `04_socket/` | 网络编程 | TCP 三次握手对应的代码位置、收发缓冲区 |
| `practice/` | 每日练习原始代码 | 2026-08 至今跟课敲的 58 个文件，原样保留 |

## 怎么跑

只需 Python 3.10+，无第三方依赖。

```bash
python 01_basics/decorator.py
python 01_basics/copy_demo.py
python 02_oop/orm_like_model.py
python 03_concurrency/threading_demo.py
python 03_concurrency/race_condition.py

# Socket 示例需要两个终端
python 04_socket/tcp_server.py
python 04_socket/tcp_client.py
```

## 学习进度

| 主题 | 状态 |
| --- | --- |
| 基础语法 | 完成 |
| 装饰器 | 完成，能写带参装饰器 |
| 深浅拷贝 | 完成，理解不可变对象的"拷贝等于引用" |
| 面向对象高级 | 进行中 |
| 多线程与 GIL | 进行中 |
| Socket 编程 | 进行中 |

## 踩过的坑

- `if __name__ ==' __main__':` 多了一个空格，整段代码静默不执行，没有任何报错。
- `print` 不是原子操作，多线程下输出会串行，出现两行挤在一起。
- 浅拷贝只复制第一层容器的引用，内层可变对象仍然共享。
- 锁的位置：只锁写回、不锁读，等于没锁。临界区必须罩住完整的"读-改-写"。
- 不加锁的 `+=` 在紧凑循环里经常跑出正确结果，这只说明窗口太小没被撞上，不代表代码安全。
