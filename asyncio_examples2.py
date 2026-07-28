import asyncio


async def work():

    print("வேலை தொடங்கியது")

    await asyncio.sleep(2)

    print("வேலை முடிந்தது")


asyncio.run(work())
