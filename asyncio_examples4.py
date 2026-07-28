import asyncio


async def worker(number):

    print(f"Worker {number} தொடங்கியது")

    await asyncio.sleep(2)

    print(f"Worker {number} முடிந்தது")


async def main():

    tasks = []

    for number in range(5):

        tasks.append(asyncio.create_task(worker(number)))

    await asyncio.gather(*tasks)


asyncio.run(main())
