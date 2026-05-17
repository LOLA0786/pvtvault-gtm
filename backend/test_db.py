import asyncio
import asyncpg

async def main():

    conn = await asyncpg.connect(
        dsn="postgresql://pvuser:pvpass@127.0.0.1:5432/privatevault?sslmode=disable"
    )

    print("CONNECTED")

    await conn.close()

asyncio.run(main())
