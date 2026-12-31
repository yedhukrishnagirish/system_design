import os
import time
import threading
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor


def task(task_id):

    print(
        f"Task: {task_id} | "
        f"Process ID: {os.getpid()} | "
        f"Thread ID: {threading.get_ident()}"
    )

    result = sum(i * i for i in range(10_000_000))

    return result


if __name__ == "__main__":

    print("CPU count:", os.cpu_count())

    # 1. Sequential execution

    print("\n--- Sequential ---")

    start = time.perf_counter()

    results = list(map(task, range(1, 6)))

    end = time.perf_counter()

    sequential_time = end - start

    print(results)


    # 2. Multithreading

    print("\n--- Multithreading ---")

    start = time.perf_counter()

    executor = ThreadPoolExecutor(max_workers=5)

    results = list(executor.map(task, range(1, 6)))

    executor.shutdown()

    end = time.perf_counter()

    thread_time = end - start

    print(results)


    # 3. Multiprocessing

    print("\n--- Multiprocessing ---")

    start = time.perf_counter()

    executor = ProcessPoolExecutor(max_workers=5)

    results = list(executor.map(task, range(1, 6)))

    executor.shutdown()

    end = time.perf_counter()

    process_time = end - start

    print(results)


    # Performance comparison

    print("\n--- Performance Comparison ---")

    print(f"Sequential     : {sequential_time:.2f} seconds")
    print(f"Multithreading : {thread_time:.2f} seconds")
    print(f"Multiprocessing: {process_time:.2f} seconds")

    print(f"Thread speedup : {sequential_time/thread_time:.2f}x")
    print(f"Process speedup: {sequential_time/process_time:.2f}x")