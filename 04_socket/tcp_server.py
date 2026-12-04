"""TCP 服务端：能同时处理多个连接（每个连接一个线程）。"""

import socket
import threading

HOST = "127.0.0.1"
PORT = 9527


def handle(conn: socket.socket, addr) -> None:
    print(f"[服务端] 来自 {addr} 的连接已建立")
    try:
        while True:
            data = conn.recv(1024)
            if not data:                       # 客户端关闭时 recv 返回空 bytes
                break
            text = data.decode("utf-8").strip()
            print(f"[服务端] 收到: {text}")
            if text == "bye":
                conn.sendall("再见\n".encode("utf-8"))
                break
            conn.sendall(f"已收到 {len(text)} 个字符\n".encode("utf-8"))
    finally:
        conn.close()
        print(f"[服务端] {addr} 断开")


def main() -> None:
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)   # 避免重启时报端口占用
    server.bind((HOST, PORT))
    server.listen(5)
    print(f"[服务端] 监听 {HOST}:{PORT}，Ctrl+C 退出")

    try:
        while True:
            conn, addr = server.accept()        # 阻塞等待，直到有客户端连上来
            threading.Thread(target=handle, args=(conn, addr), daemon=True).start()
    except KeyboardInterrupt:
        print("\n[服务端] 关闭")
    finally:
        server.close()


if __name__ == "__main__":
    main()
