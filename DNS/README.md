# Day 2 — DNS and load balancers

DNS maps a hostname to IP addresses. A records hold IPv4 addresses. One hostname can have several A records.

## Run on your Mac

Save this as `dns_lookup.py`.

```python
import socket

host = "www.google.com"
name, aliases, ips = socket.gethostbyname_ex(host)
print("Host:", host)
print("IPv4 addresses:", ips)
```

From the same folder, run `python3 dns_lookup.py`.

## Check the result

Look for one or more IPv4 addresses. The list can vary by location and time. It shows what your Mac resolved, so you cannot count backend servers from it.

## Example with a public load balancer

| Component | Example IP addresses | Who connects? |
|---|---|---|
| Public load balancer for api.example.com | 192.0.2.10 | Client |
| Private Django servers | 10.0.0.11, 10.0.0.12 | Load balancer |

The client connects to the public IP. The load balancer forwards the request to a private server. A single load balancer can also expose several public IPs, for example across availability zones.
