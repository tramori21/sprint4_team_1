from elasticsearch import AsyncElasticsearch
from src.api.core.config import settings

es: AsyncElasticsearch | None = None


async def get_elastic() -> AsyncElasticsearch:
    return es
