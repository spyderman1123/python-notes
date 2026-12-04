"""装饰器：从最朴素的形式推到能带参数、能保留元信息、能应用到方法上。"""

import functools
import time


# ---------- 1. 最朴素的装饰器 ----------
def timer(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        cost = time.perf_counter() - start
        print(f"[timer] {func.__name__} 耗时 {cost * 1000:.2f} ms")
        return result

    return wrapper


@timer
def slow_add(a, b):
    time.sleep(0.1)
    return a + b


# ---------- 2. 不加 wraps 的后果 ----------
print("--- 未使用 functools.wraps ---")
print("函数名变成了:", slow_add.__name__)  # wrapper，而不是 slow_add
print("docstring 丢了:", slow_add.__doc__)   # None


# ---------- 3. 正确写法 ----------
def timer_v2(func):
    @functools.wraps(func)          # 把 __name__ / __doc__ / __wrapped__ 搬回来
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"[timer_v2] {func.__name__} 耗时 {(time.perf_counter() - start) * 1000:.2f} ms")
        return result

    return wrapper


@timer_v2
def slow_mul(a, b):
    """两数相乘，故意慢一点。"""
    time.sleep(0.05)
    return a * b


# ---------- 4. 带参数的装饰器：要再套一层 ----------
def retry(times=3, delay=0.2):
    """装饰器工厂：retry(5) 返回一个真正的装饰器。"""

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_error = None
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:          # noqa: BLE001
                    last_error = exc
                    print(f"[retry] 第 {attempt} 次失败: {exc}")
                    time.sleep(delay)
            raise last_error

        return wrapper

    return decorator


_attempts = 0


@retry(times=3, delay=0.05)
def flaky():
    global _attempts
    _attempts += 1
    if _attempts < 3:
        raise ValueError("网络抖动")
    return "第三次终于成功"


# ---------- 5. 装饰方法时 self 会自动进入 args ----------
def log_call(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[log] 调用 {func.__qualname__}，参数 {args[1:]}")
        return func(*args, **kwargs)

    return wrapper


class Account:
    def __init__(self, balance: float) -> None:
        self.balance = balance

    @log_call
    def withdraw(self, amount: float) -> float:
        if amount > self.balance:
            raise ValueError("余额不足")
        self.balance -= amount
        return self.balance


if __name__ == "__main__":
    print("slow_add(1, 2) =", slow_add(1, 2))
    print()

    print("--- 使用 functools.wraps ---")
    print("函数名:", slow_mul.__name__)
    print("docstring:", slow_mul.__doc__)
    print("slow_mul(3, 4) =", slow_mul(3, 4))
    print()

    print("flaky() =", flaky())
    print()

    acc = Account(100)
    print("余额:", acc.withdraw(30))
