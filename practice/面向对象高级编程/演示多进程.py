"""

案例:演示多进程入门案例

多进程的目的：
          它属于多任务的一种实现方式,目的是充分利用CPU资源,提高程序执行效率



实现方式:
      1.导包
      2.创建进程对象，关联目标函数.
      3.启动进程.
"""

#导包
import multiprocessing
import time
#1.定义函数表示编写代码.
def coding():
    for i in range(1,11):
        time.sleep(0.1)#可以模拟耗时操作，更好的查看多任务执行效果.
        print(f'正在敲第{i}编代码')

#2.定义函数表示听音乐
def music():
    for i in range(1,11):
        time.sleep(0.1)
        print(f'正在听第{i}编音乐!......')


#3.创建两个进程对象,分别关联上述的两个目标函数.
# coding()
# music()
#3.进程p1关联coding 函数，p1进程抢到了(CPU资源了),就会执行这个函数
if __name__=='__main__':
 p1=multiprocessing.Process(target=coding)
 p2=multiprocessing.Process(target=music)

#4.启动进程.大白话:表示进程启动了,就可以开始抢CPU资源

 p1.start()
 p2.start()