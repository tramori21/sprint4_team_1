from pydantic import BaseSettings


class Settings(BaseSettings):
    project_name: str
    elastic_host: str
    elastic_port: int
    elastic_schema: str
    redis_host: str
    redis_port: int

    class Config:
        env_file = ".env"


settings = Settings()
