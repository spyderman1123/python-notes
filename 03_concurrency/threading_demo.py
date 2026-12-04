"""threading 基础：三个线程真正并发执行，主线程先启动再干活。"""

import threading
import time


def coding():
    for i in range(1, 11):
        time.sleep(0.1)
        print(f"正在敲第{i}遍代码...")


def music():
    for i in range(1, 11):
        time.sleep(0.1)
        print(f"正在听第{i}首音乐...")


if __name__ == "__main__":
    t1 = threading.Thread(target=coding)
    t2 = threading.Thread(target=music)

    # 先启动子线程，再由主线程干活，三种输出才会交替出现
    t1.start()
    t2.start()

    for _ in range(5):
        time.sleep(0.1)
        print("我是 main")

    # join：主线程等子线程结束，保证退出前所有输出都写完
    t1.join()
    t2.join()
    print("全部结束")
