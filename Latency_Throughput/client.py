import time
import urllib.request

url = "http://127.0.0.1:8000"

start = time.perf_counter()

for i in range(1, 11):

    request = urllib.request.Request(
        url, headers={"X-Request-ID": str(i)}
    )

    request_start = time.perf_counter()

    response = urllib.request.urlopen(request)
    response.read()
    response.close()

    request_end = time.perf_counter()

    print(
        f"ID: {i} | "
        f"Start: {(request_start-start)*1000:.2f} ms | "
        f"End: {(request_end-start)*1000:.2f} ms | "
        f"Latency: {(request_end-request_start)*1000:.2f} ms"
    )