"""Async resources need async setup and teardown; both forms are equivalent."""

import asyncio
from contextlib import asynccontextmanager


class Connection:
    async def connect(self) -> None:
        await asyncio.sleep(0.05)
        print("connected")

    async def close(self) -> None:
        print("closed")


class ManagedConnection:
    def __init__(self) -> None:
        self.conn = Connection()

    async def __aenter__(self) -> Connection:
        await self.conn.connect()
        return self.conn

    async def __aexit__(self, exc_type, exc, tb) -> bool:
        await self.conn.close()
        return False                   # do not suppress exceptions


@asynccontextmanager
async def connection():
    conn = Connection()
    await conn.connect()
    try:
        yield conn
    finally:
        await conn.close()


async def main() -> None:
    async with ManagedConnection() as conn:
        print("class-based body, connected:", conn is not None)

    try:
        async with connection():
            print("generator-based body")
            raise ValueError("boom")
    except ValueError as exc:
        print("caught:", exc)


if __name__ == "__main__":
    asyncio.run(main())
