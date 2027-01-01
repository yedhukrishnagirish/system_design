import asyncio
import time
import threading


def sync_task(task_id):

    print(f"Task {task_id} started | Thread: {threading.get_ident()}")

    time.sleep(2)

    print(f"Task {task_id} finished")


async def async_task(task_id):

    print(f"Task {task_id} started | Thread: {threading.get_ident()}")

    await asyncio.sleep(2)

    print(f"Task {task_id} finished")


async def main():

    await asyncio.gather(
        async_task(1),
        async_task(2),
        async_task(3)
    )


if __name__ == "__main__":

    print("--- Synchronous ---")

    start = time.perf_counter()

    for i in range(1, 4):
        sync_task(i)

    end = time.perf_counter()

    print(f"Total time: {end-start:.2f} seconds")


    print("\n--- Asynchronous ---")

    start = time.perf_counter()

    asyncio.run(main())

    end = time.perf_counter()

    print(f"Total time: {end-start:.2f} seconds")