import socket


domains = ["www.google.com", "www.amazon.com", "www.github.com"]

for domain in domains:
    print(domain, socket.gethostbyname(domain))