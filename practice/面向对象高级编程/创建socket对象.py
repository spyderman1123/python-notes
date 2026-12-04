"""
案例:演示socket对象的创建.


网络编程介绍:
       概述:
           网络贬称也叫网络通信，socket通信，即：通信双方都独有自己的socket对象.
           数据在socket之间通过数据报包(UDP协议)或者字节流(TCP协议)的形式进行传输.
        大白话举例:
            你和你遥远的朋友在聊天，看看你们两个人在交互，其实是通过两部手机(双方各自的手机)来交互.

"""

    #导包
import socket


#创建socket对象
#参1：Address Family, 地址族，即:IPv4还是Ipv6,默认值:AF_INET(ipv4) AF_INET6(ipv6)
#参2:Socket Type,socket类型，即：TCP还是UDP,默认值:SOCK_STREAM(TCP)  SOCK_DGRAM(UDP)
socket_obj=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
print(socket_obj)




