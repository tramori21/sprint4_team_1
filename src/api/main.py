from fastapi import FastAPI
from fastapi.responses import ORJSONResponse
from elasticsearch import AsyncElasticsearch
import redis.asyncio as redis

from src.api.core.config import settings
from src.api.db.elastic import es
from src.api.db.redis import redis_client


app = FastAPI(
    title=settings.project_name,
    default_response_class=ORJSONResponse,
)


@app.on_event("startup")
async def startup():
    global es, redis_client
    es = AsyncElasticsearch(
        hosts=f"{settings.elastic_schema}://{settings.elastic_host}:{settings.elastic_port}"
    )
    redis_client = redis.Redis(
        host=settings.redis_host,
        port=settings.redis_port,
        decode_responses=True,
    )


@app.on_event("shutdown")
async def shutdown():
    await es.close()
    await redis_client.close()


@app.get("/health")
async def health():
    return {"status": "ok"}
