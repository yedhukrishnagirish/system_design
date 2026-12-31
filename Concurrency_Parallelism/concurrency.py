import time
from concurrent.futures import ThreadPoolExecutor

def task(request_id):
    print(f"Request {request_id} started")
    time.sleep(1)
    print(f"Request {request_id} finished")


# Sequential execution
print("Sequential execution")


start = time.perf_counter()
print(f"Starts time Sequential: {start:.2f} seconds")

for i in range(1, 6):
    task(i)

end = time.perf_counter()

print(f"Total time: {end-start:.2f} seconds")


# Concurrent execution
print("Concurrent execution")

start = time.perf_counter()
print(f"Starts time Concurrent: {start:.2f} seconds")

executor = ThreadPoolExecutor(max_workers=5)

list(executor.map(task, range(1, 6)))

executor.shutdown()

end = time.perf_counter()

print(f"Total time: {end-start:.2f} seconds")