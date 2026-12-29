import socket
import ssl

domain = "example.com"

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((domain, 443))

context = ssl.create_default_context()

secure_client = context.wrap_socket(
    client,
    server_hostname=domain
)

request = (
    "GET / HTTP/1.1\r\n"
    "Host: example.com\r\n"
    "Connection: close\r\n\r\n"
)

secure_client.sendall(request.encode())

response = secure_client.recv(4096)

print(response.decode(errors="replace"))

secure_client.close()