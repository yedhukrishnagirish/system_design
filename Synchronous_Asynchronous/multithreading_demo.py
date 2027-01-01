import threading
import os
import time
from concurrent.futures import ThreadPoolExecutor


def task(name, seconds):

    print(f"{name} started | PID: {os.getpid()} | TID: {threading.get_ident()}")

    time.sleep(seconds)

    print(f"{name} finished")


start = time.perf_counter()

executor = ThreadPoolExecutor(max_workers=3)

executor.submit(task, "A", 5)
executor.submit(task, "B", 2)
executor.submit(task, "C", 1)

executor.shutdown()

print("Total time:", round(time.perf_counter() - start, 2))