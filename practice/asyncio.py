import asyncio

async def task():
    print("Task Started")
    await asyncio.sleep(2)
    print("Task Completed")

async def main():
    await task()

asyncio.run(main())