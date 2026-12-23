import asyncio
import time

async def main():
    reader, writer = await asyncio.open_connection("localhost", 6380)
    n = 10000
    start = time.perf_counter()
    for i in range(n):
        writer.write(f"SET key{i} value{i}\n".encode())
        await writer.drain()
        await reader.readline()

    elapsed = time.perf_counter() - start
    print(f"{n / elapsed:.0f} commands per second")
    writer.close()

asyncio.run(main())