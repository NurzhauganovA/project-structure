from typing import List

from pydantic import Field
from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)


class Postgres(BaseSettings):
    host: str = Field("127.0.0.1", env="POSTGRES_HOST")
    port: int = Field(5432, env="POSTGRES_PORT")
    user: str = Field("myuser", env="POSTGRES_USER")
    password: str = Field("mypassword", env="POSTGRES_PASSWORD")
    database: str = Field("mydatabase", env="POSTGRES_DB")
    pool_min_size: int | None = Field(None, env="POSTGRES_POOL_MIN_SIZE")
    pool_max_size: int | None = Field(None, env="POSTGRES_POOL_MAX_SIZE")

    @property
    def uri(self) -> str:
        return f"postgres://{self.user}:{self.password}@{self.host}:{self.port}/{self.database}"


class API(BaseSettings):
    debug: bool = Field(False, env="DEBUG")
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
        "warehouse.api.models",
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
    tortoise: Tortoise = Tortoise()

    model_config = SettingsConfigDict(case_sensitive=False)


conf = Settings()
