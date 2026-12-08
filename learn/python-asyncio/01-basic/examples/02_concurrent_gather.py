"""Sequential awaits take the sum of the delays; gather takes the longest."""

import asyncio
import time


async def fetch(name: str, delay: float) -> str:
    await asyncio.sleep(delay)
    return f"{name} done"


async def main() -> None:
    names = ("users", "orders", "invoices")

    start = time.perf_counter()
    for name in names:
        print(await fetch(name, 0.4))
    print(f"sequential: {time.perf_counter() - start:.2f}s\n")

    start = time.perf_counter()
    results = await asyncio.gather(*(fetch(name, 0.4) for name in names))
    print(results)
    print(f"gather:     {time.perf_counter() - start:.2f}s")


if __name__ == "__main__":
    asyncio.run(main())
