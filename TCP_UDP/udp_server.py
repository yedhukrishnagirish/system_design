import socket

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server.bind(("127.0.0.1", 8000))

print("UDP server running...")

try:
    while True:
        data, address = server.recvfrom(1024)

        print("Client address:", address)
        print("Client says:", data.decode())

        server.sendto(b"Hello from server", address)

finally:
    server.close()