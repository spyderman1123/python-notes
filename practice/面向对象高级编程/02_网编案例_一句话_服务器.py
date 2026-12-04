"""
案例: 网编入门案例，服务器端给客户端发送消息，客户端给出回执信息.

服务器端开发流程:
    1.创建服务器端Socket对象.
    2.绑定IP地址和端口号.
    3.设置最大监听数.
    4.等待客户端申请建立链接.
    5.给客户端发送消息.
    6.接受客户端的信息并打印.
    7.释放资源.


细节:
    客户端和服务器是通过字节流(byte)的形式实现的.

"""
# #导包
import socket

#1.创建服务器端Socket对象.ipv4,字节流(TCP)
server_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
#2.绑定IP地址和端号.
server_socket.bind(('127.0.0.1',10086))
#3设置最大监听数
server_socket.listen(5)


while True:
    try:
        #4.等待客户端申请建立链接
        accept_socket,client_info=server_socket.accept()
        #5.给客户端发送消息
        accept_socket.send(b'Welocome TO Socket!')
        #6.接受客户端的信息并打印.
        data=accept_socket.recv(1024).decode('utf-8')
        print(f'服务器端收到 来自{client_info}的信息:{data}')
        #7释放资源
        accept_socket.close()   #服务器一般不关闭
    except:
        pass

#扩展:设置端口号重用，目的是:快速重启服务器(服务器关闭后,立即释放端口)
#参1:当前的套接对象。参2：选项名，参3：该选项的值
server_socket.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,True)




# import socket

# server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# server_socket.bind(('127.0.0.1', 10086))
# server_socket.listen(5)
# print("✅ 服务端启动，等待客户端连接...")

# accept_socket, client_info = server_socket.accept()
# print(f"客户端 {client_info} 连上了！")

# while True:
#     # 接收客户端消息
#     data = accept_socket.recv(1024).decode('utf-8')
#     if not data or data == 'exit':
#         print("客户端退出了")
#         break
#     print(f"收到客户端：{data}")
#     # 回复消息
#     msg = input("请输入回复：")
#     accept_socket.send(msg.encode("utf-8"))

# accept_socket.close()
# server_socket.close()

