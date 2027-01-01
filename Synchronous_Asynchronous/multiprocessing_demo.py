import os
import time
import threading
import psutil
from concurrent.futures import ProcessPoolExecutor


def task(name):

    process = psutil.Process()

    cpu_core = (
        process.cpu_num()
        if hasattr(process, "cpu_num")
        else "Unavailable on macOS"
    )

    print(
        f"Task: {name} | "
        f"PID: {os.getpid()} | "
        f"TID: {threading.get_native_id()} | "
        f"CPU Core: {cpu_core}",
        flush=True
    )

    start = time.perf_counter()

    result = sum(i * i for i in range(100_000_000))

    end = time.perf_counter()

    print(
        f"Task {name} finished | "
        f"Time: {end-start:.2f} seconds",
        flush=True
    )

    return result


if __name__ == "__main__":

    print("Physical cores:", psutil.cpu_count(logical=False))
    print("Logical cores:", psutil.cpu_count(logical=True))
    print("Parent PID:", os.getpid())

    start = time.perf_counter()

    executor = ProcessPoolExecutor(max_workers=3)

    results = list(executor.map(task, ["A", "B", "C"]))

    executor.shutdown()

    end = time.perf_counter()

    print("Results:", results)
    print(f"Total time: {end-start:.2f} seconds")