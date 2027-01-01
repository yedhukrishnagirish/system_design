import asyncio
import threading
import os
import time


async def task(name, seconds):

    print(f"{name} started | PID: {os.getpid()} | TID: {threading.get_ident()}")

    await asyncio.sleep(seconds)

    print(f"{name} finished")


async def main():

    await asyncio.gather(
        task("A", 5),
        task("B", 2),
        task("C", 1)
    )


start = time.perf_counter()

asyncio.run(main())

print("Total time:", round(time.perf_counter() - start, 2))