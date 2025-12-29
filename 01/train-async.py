import asyncio
import time

async def task(name: str, delay: float) -> None:
    print(f'[START] {name}')
    
    await asyncio.sleep(delay)
    
    print(f'[END] {name}')

async def main():
    start = time.time()

    await asyncio.gather(
        task("A", 2),
        task("B", 2),
        task("C", 3)
    )
    
    elapsed = time.time() - start
    print(f'Total elapsed : {elapsed:.2f}s')
    
if __name__ == "__main__":
    asyncio.run(main())