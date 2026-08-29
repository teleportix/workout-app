from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import PostgresDsn, Field


class Settings(BaseSettings):
    database_url: PostgresDsn = Field(repr=False)

    model_config = SettingsConfigDict(env_file='.env')


settings = Settings()