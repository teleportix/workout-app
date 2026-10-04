from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import PostgresDsn, Field

class Settings(BaseSettings):
    # DATABASE_URL: PostgresDsn = Field(repr=False)
    OAUTH_GOOGLE_CLIENT_ID: str
    OAUTH_GOOGLE_CLIENT_SECRET_KEY: str = Field(repr=False)

    model_config = SettingsConfigDict(env_file='.env')


settings = Settings()