import asyncio
import time

async def fetch_data(source: str, delay: float) -> str:
    print(f" -> Starting: {source}")
    await asyncio.sleep(delay) # simulate different API respone times
    print(f" ✅ Done: {source}")
    return f"Results from {source}"

# SLOW way — sequential (still async but awaiting one at a time)
async def fetch_sequential():
    start = time.perf_counter()

    r1 = await fetch_data("OpenAI API",    2.0)
    r2 = await fetch_data("Vector DB",     1.5)
    r3 = await fetch_data("PostgreSQL",    1.0)

    elapsed = time.perf_counter() - start
    print(f"\nSequential took: {elapsed:.2f}s")
    print(f"Results: {[r1, r2, r3]}")

# FAST way — concurrent (all run at the same time)
async def fetch_concurrent():
    start = time.perf_counter()

    results = await asyncio.gather(
        fetch_data("OpenAI API",    2.0),
        fetch_data("Vector DB",     1.5),
        fetch_data("PostgreSQL",    1.0),
    )

    elapsed = time.perf_counter() - start
    print(f"\nConcurrent took: {elapsed:.2f}s")
    print(f"Results: {results}")

async def main():
    print("=== Sequential ===")
    await fetch_sequential()

    print("\n=== Concurrent ===")
    await fetch_concurrent()

asyncio.run(main())