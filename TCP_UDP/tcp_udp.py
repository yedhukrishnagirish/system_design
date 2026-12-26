import socket

tcp_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print(tcp_socket)
print(udp_socket)

tcp_socket.close()
udp_socket.close()