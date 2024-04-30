import socket

def chuli_kehuduan_qingqiu(client_socket):
    # 接受客户端发送的数据
    data = client_socket.recv(1024).decode('utf-8')
    print(data)

    # 发送响应给客户端
    response = '接收到的数据为：' + data
    client_socket.send(response.encode())

    # 关闭与客户端的连接
    client_socket.close()

# 创建一个TCP套接字
server_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

# 绑定套接字到本地地址和端口
server_address = ('192.168.101.163', 8080)
server_socket.bind(server_address)

# 让默认的套接字由主动变为被动
server_socket.listen(128)
while True:
    # 建立客户端连接
    client_socket,addr = server_socket.accept()
    print('%s:%s已连接' % (addr[0],addr[1]))
    chuli_kehuduan_qingqiu(client_socket)


# 关闭服务端套接字
server_socket.close()







