"""竞态条件与锁。

结论先行：GIL 只保证"单条字节码"原子，而 value += 1 背后是
读 → 加载常量 → 相加 → 写回 四条字节码。线程只要在这中间被切走，
两个线程就可能读到同一个旧值，各自 +1 后写回，其中一次更新凭空消失。

下面的三次实验说明了三件事：
1. 纯计算的死循环里很难复现（切换点太少，CPython 3.13 甚至经常一次不丢）
2. 读和写之间只要有阻塞点（sleep / IO / 网络 / 数据库），丢更新几乎必然发生
3. 加锁能修好，但代价是串行化
"""

import dis
import sys
import threading
import time

N = 20_000


def show_bytecode() -> None:
    """让 += 的真面目露出来。"""

    def inc(counter):
        counter[0] += 1

    print("=== counter[0] += 1 的字节码 ===")
    dis.dis(inc)
    print("注意 BINARY_SUBSCR（读）和 STORE_SUBSCR（写）之间没有任何保护。\n")


def run(workers: int, use_lock: bool, gap: bool, n: int = N) -> None:
    counter = [0]
    lock = threading.Lock() if use_lock else None

    def critical_section() -> None:
        # 读和写之间主动让出 GIL，模拟一次真实 IO（网络、数据库、文件）
        value = counter[0]
        if gap:
            time.sleep(0)
        counter[0] = value + 1

    def work() -> None:
        for _ in range(n):
            if use_lock:
                # 锁必须罩住完整的"读-改-写"，只锁写回等于没锁
                with lock:
                    critical_section()
            else:
                critical_section()

    threads = [threading.Thread(target=work) for _ in range(workers)]
    start = time.perf_counter()
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    cost = time.perf_counter() - start

    expected = n * workers
    lost = expected - counter[0]
    print(
        f"线程={workers} 目标={expected:,} 实际={counter[0]:,} "
        f"丢失={lost:,} 耗时={cost:.3f}s"
    )


if __name__ == "__main__":
    show_bytecode()

    print("=== 实验一：紧凑的 += 循环（不加锁）===")
    run(workers=4, use_lock=False, gap=False)
    print("说明：循环体里没有函数调用、没有阻塞，GIL 很少有机会在读写之间切换，")
    print("      所以结果经常是正确的——这会让人误以为代码没问题。\n")

    print("=== 实验二：读和写之间有一个阻塞点（不加锁）===")
    run(workers=4, use_lock=False, gap=True)
    print("说明：只要中间有任何可能让出 GIL 的操作（sleep、文件、网络、数据库查询），")
    print("      丢失的更新会非常明显。\n")

    print("=== 实验三：同样的阻塞点，但加锁 ===")
    run(workers=4, use_lock=True, gap=True)
    print("说明：结果恢复正确，代价是临界区被串行化。\n")

    print(f"当前线程切换间隔 sys.getswitchinterval() = {sys.getswitchinterval()} 秒")
    print("结论：GIL 不是锁，它保护的是解释器内部状态，不是你的业务数据。")
