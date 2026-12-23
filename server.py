import asyncio 
from store import Store 
from parser import parse
from handler import handle 

store = Store("data.log")

#async lets function pause while it waits 
async def handle_client(reader, writer):
    while True:
        data = await reader.readline()
        #breaks if client goes away
        if not data:
            break
        parsed = parse(data.decode())
        if parsed is None:
            continue
        try:
            reply = handle(store, parsed[0], parsed[1])
        except Exception:
            reply = "Error bad command"
        writer.write((str(reply) + "\n").encode())
        await writer.drain()
    writer.close()

    #infinte cleanup loop 

async def cleanup_loop():
    while True:
        await asyncio.sleep(1)
        store.cleanup()

#main opens server on port 6380 then runs handle client for ever client
async def main():
    asyncio.create_task(cleanup_loop())
    server = await asyncio.start_server(handle_client, "0.0.0.0", 6380)
    async with server:
        await server.serve_forever()

asyncio.run(main())

