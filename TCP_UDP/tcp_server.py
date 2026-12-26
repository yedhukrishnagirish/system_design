import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind(("127.0.0.1", 8000))

server.listen()

print("Server running...")

try:
    while True:
        client, address = server.accept()

        print("Connected to:", address)

        data = client.recv(1024)

        print("Client says:", data.decode())

        client.sendall(b"Hello from server")

        client.close()

finally:
    server.close()