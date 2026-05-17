import asyncio
import asyncpg

async def main():

    conn = await asyncpg.connect(
        user="pvuser",
        password="pvpass",
        database="privatevault",
        host="127.0.0.1",
        port=55432
    )

    print("CONNECTED")

    await conn.close()

asyncio.run(main())
