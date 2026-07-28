import asyncio


async def fetch_server(server):

    print(f"{server} தகவல் பெறப்படுகிறது...")

    await asyncio.sleep(2)

    print(f"{server} முடிந்தது.")


async def main():

    servers = ["Web Server", "Database", "Redis", "API"]

    tasks = [asyncio.create_task(fetch_server(server)) for server in servers]

    await asyncio.gather(*tasks)


asyncio.run(main())
