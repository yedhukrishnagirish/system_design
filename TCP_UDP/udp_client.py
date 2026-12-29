import socket

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

client.settimeout(5)

client.sendto(b"Hello from client", ("127.0.0.1", 8000))

try:
    data, address = client.recvfrom(1024)

    print("Server says:", data.decode())

except socket.timeout:
    print("Server did not respond")

finally:
    client.close()