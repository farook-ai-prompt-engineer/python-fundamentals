import asyncio


async def download():

    print("Download தொடங்கியது")

    await asyncio.sleep(2)

    print("Download முடிந்தது")


async def main():

    task = asyncio.create_task(download())

    await task


asyncio.run(main())
