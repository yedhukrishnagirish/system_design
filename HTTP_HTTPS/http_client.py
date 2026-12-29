import socket

domain = "example.com"

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((domain, 80))

request = (
    "GET / HTTP/1.1\r\n"
    "Host: example.com\r\n"
    "Connection: close\r\n\r\n"
)

client.sendall(request.encode())

response = client.recv(4096)

print(response.decode(errors="replace"))

client.close()