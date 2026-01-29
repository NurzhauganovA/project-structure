from typing import List

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Postgres(BaseSettings):
    host: str = Field("127.0.0.1", env="POSTGRES_HOST")
    port: int = Field(5432, env="POSTGRES_PORT")
    user: str = Field("warehouse", env="POSTGRES_USER")
    password: str = Field("warehouse", env="POSTGRES_PASSWORD")
    database: str = Field("warehouse", env="POSTGRES_DB")

    @property
    def uri(self) -> str:
        return f"postgres://{self.user}:{self.password}@{self.host}:{self.port}/{self.database}"


class Redis(BaseSettings):
    host: str = Field("127.0.0.1", env="REDIS_HOST")
    port: int = Field(6379, env="REDIS_PORT")

    @property
    def uri(self) -> str:
        return f"redis://{self.host}:{self.port}"


class API(BaseSettings):
    log_level: str = Field("info", env="LOG_LEVEL")
    host: str = Field("0.0.0.0", env="API_HOST")
    port: int = Field(5000, env="PORT")
    generate_schemas: bool = Field(False, env="DB_GENERATE_SCHEMAS")


class Connections(BaseSettings):
    @property
    def default(self) -> str:
        postgres = Postgres()
        return postgres.uri


class Versions(BaseSettings):
    models: List[str] = [
        "app.models",
        "app.models.item",
    ]
    default_connection: str = "default"


class Apps(BaseSettings):
    versions: Versions = Versions()


class Tortoise(BaseSettings):
    connections: Connections = Connections()
    apps: Apps = Apps()
    use_tz: bool = False


class Settings(BaseSettings):
    api: API = API()
    postgres: Postgres = Postgres()
    redis: Redis = Redis()
    tortoise: Tortoise = Tortoise()

    model_config = SettingsConfigDict(case_sensitive=False)


conf = Settings()
tortoise_orm = conf.model_dump()["tortoise"]
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                