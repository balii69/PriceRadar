from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str = "PriceRadar"
    DEBUG: bool = True
    # később: DATABASE_URL, REDIS_URL, stb.

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()
