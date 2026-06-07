from neo4j import AsyncGraphDatabase
from app.core.config import settings
from typing import Any, List


class Neo4jClient:
    def __init__(self, uri: str = None, user: str = None, password: str = None):
        self.uri = uri or settings.NEO4J_URI
        self.user = user or settings.NEO4J_USER
        self.password = password or settings.NEO4J_PASSWORD
        self._driver = None

    def get_driver(self):
        if self._driver is None:
            self._driver = AsyncGraphDatabase.driver(self.uri, auth=(self.user, self.password))
        return self._driver

    async def close(self):
        if self._driver:
            await self._driver.close()

    async def run(self, query: str, parameters: dict = None) -> List[Any]:
        driver = self.get_driver()
        async with driver.session() as session:
            result = await session.run(query, parameters or {})
            records = []
            async for r in result:
                records.append(r.data())
            return records

    async def run_write(self, query: str, parameters: dict = None):
        driver = self.get_driver()
        async with driver.session() as session:
            await session.execute_write(lambda tx: tx.run(query, parameters or {}))


neo4j = Neo4jClient()
