"""A coroutine suspends at await and resumes when its I/O is done."""

import asyncio


async def fetch_status(service: str) -> str:
    print(f"  contacting {service} ...")
    await asyncio.sleep(0.1)          # stands in for network I/O
    return f"{service}: ok"


async def main() -> None:
    print("before await")
    result = await fetch_status("database")
    print(result)
    print("after await")


if __name__ == "__main__":
    asyncio.run(main())
