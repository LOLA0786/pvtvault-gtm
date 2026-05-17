import asyncpg

class Database:

    def __init__(self):
        self.pool = None

    async def connect(self):

        self.pool = await asyncpg.create_pool(
            user="pvuser",
            password="pvpass",
            database="privatevault",
            host="127.0.0.1",
            port=55432,
            min_size=1,
            max_size=10
        )

    async def disconnect(self):

        if self.pool:
            await self.pool.close()

    async def execute(self, query: str, *args):

        async with self.pool.acquire() as conn:
            return await conn.execute(query, *args)

    async def fetch(self, query: str, *args):

        async with self.pool.acquire() as conn:
            return await conn.fetch(query, *args)

db = Database()
