"""
案例:文件上传案例，客户端代码.
回顾:网编客户端实现流程.
    1.创建服务器端Socket对象.
    2.绑定ip 和端口号.
    3.关联数据源文件,读取内容，写给服务器端
    4.释放资源.

"""

import socket

# 1.创建服务器端Socket对象.
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# 2.绑定ip 和端口号.
client_socket.connect(("127.0.0.1",6666))
# 3.关联数据源文件,读取内容，写给服务器端
#3.1关联数据源数据
with open(r'.vscode\面向对象高级编程\1.png','rb') as src_f:
#3.2循环读取内容
  while True:
    # 3.3具体的读取操作
    data=src_f.read(8192)
    #3.4把读取到的数据写给服务器端
   
    #3.5如果读取到的数据为空,说明文件读取完毕。
    if len(data)==0:
      break
    client_socket.send(data)

client_socket.shutdown(socket.SHUT_WR)
#4.接收回执信息
print(f'客户端收到:{client_socket.recv(1024).decode("utf-8")}')
# 5.释放资源.
client_socket.close()
