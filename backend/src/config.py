from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import PostgresDsn, Field
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

class Settings(BaseSettings):
    database_url: PostgresDsn = Field(repr=False)

    OAUTH_GOOGLE_CLIENT_ID: str
    OAUTH_GOOGLE_CLIENT_SECRET_KEY: str = Field(repr=False)
    OAUTH_GOOGLE_REDIRECT_URI: str

    model_config = SettingsConfigDict(env_file=BASE_DIR / '.env')


settings = Settings()