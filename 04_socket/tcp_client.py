"""TCP 客户端：先启动 tcp_server.py，再运行本文件。"""

import socket

HOST = "127.0.0.1"
PORT = 9527


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, PORT))            # 三次握手发生在这里
        print(f"[客户端] 已连接 {HOST}:{PORT}")

        for msg in ["hello", "今天学了 socket", "bye"]:
            client.sendall(msg.encode("utf-8"))
            reply = client.recv(1024).decode("utf-8").strip()
            print(f"[客户端] 发送 {msg!r} -> 收到 {reply!r}")


if __name__ == "__main__":
    main()
