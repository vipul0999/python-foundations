import asyncio
import time

# --- 1. Basic coroutine ---
async def greet(name: str) -> str:
    await asyncio.sleep(1)  # simulates waiting (like an API call)
    return f"Hello, {name}!"

# --- 2. Running a single coroutine ---
async def main_single():
    result = await greet("Vipul")
    print(result)

# --- 3. Sequential vs Concurrent ---
async def fetch_data(source: str, delay: float) -> str:
    print(f"  Starting fetch from {source}...")
    await asyncio.sleep(delay)  # simulate network wait
    print(f"  Done fetching from {source}")
    return f"Data from {source}"

async def sequential_fetches():
    """The bad way — waits for each one to finish before starting next."""
    start = time.perf_counter()
    r1 = await fetch_data("LLM-API", 2.0)
    r2 = await fetch_data("Database", 1.5)
    r3 = await fetch_data("VectorDB", 1.0)
    elapsed = time.perf_counter() - start
    print(f"Sequential: {elapsed:.2f}s | Results: {[r1, r2, r3]}\n")

async def concurrent_fetches():
    """The good way — all three start immediately."""
    start = time.perf_counter()
    results = await asyncio.gather(
        fetch_data("LLM-API", 2.0),
        fetch_data("Database", 1.5),
        fetch_data("VectorDB", 1.0),
    )
    elapsed = time.perf_counter() - start
    print(f"Concurrent: {elapsed:.2f}s | Results: {results}\n")

# --- 4. Putting it together ---
async def main():
    print("=== Single coroutine ===")
    await main_single()

    print("\n=== Sequential fetches ===")
    await sequential_fetches()

    print("=== Concurrent fetches ===")
    await concurrent_fetches()

if __name__ == "__main__":
    asyncio.run(main())