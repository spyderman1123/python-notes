"""
案例: 演示获取进程编号.

进程编号的解释:
   概述:
       在设备中,每个程序(进程)都有自己的唯一进程id,当程序释放的时候,该进程id也会释放.即：进程id是可以重复使用的.
   目的:
       1.查看子进程和父进程的关系,方便管理.
       2.例如:杀死指定进程,创建子进程...
   格式:
       查看当前进程的pid:
              os模块(operating,系统模块)的getpid()         get Process id
              multiprocessing#current_process()的pid属性


       查看当前进程的pid:   parent process id(父进程id)
         os#getppid()

细节:
    main中创建的进程,如果没有特殊指定,它的父进程都是main进程,
    而main进程的父进程是vscode的pid

"""

#导包
import multiprocessing
import time
import os
#1.定义函数表示编写代码.
def coding():
    for i in range(1,11):
        time.sleep(0.1)#可以模拟耗时操作，更好的查看多任务执行效果.
        print(f'正在敲第{i}编代码')
    print(f'p1进程的pid: {os.getpid()},{multiprocessing.current_process().pid},父进程的id(ppid为):{os.getppid()}')

#2.定义函数表示听音乐
def music():
    for i in range(1,11):
        time.sleep(0.1)
        print(f'正在听第{i}编音乐!......')
    print(f'p2进程的pid: {os.getpid()},{multiprocessing.current_process().pid},父进程的id(ppid为):{os.getppid()}')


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
 p1.join()
 p2.join()
#5.查看主进程信息.
 print(f'main进程的pid:{os.getpid()},{multiprocessing.current_process().pid},父进程id(ppid为):{os.getppid()}')