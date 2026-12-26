from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str = "Agent Orchestration System"
    APP_ENV: str = "development"
    DEBUG: bool = True
    API_HOST: str = "127.0.0.1"
    API_PORT: int = 8000

    OPENAI_API_KEY: str = ""
    ANTHROPIC_API_KEY: str = ""

    OPENAI_MODEL: str = ""
    ANTHROPIC_MODEL: str = ""

    DATABASE_URL: str = ""
    REDIS_URL: str = "redis://localhost:6379/0"

    CHROMA_PERSIST_DIRECTORY: str = "./data/chroma"
    SECRET_KEY: str = "development-only-change-this"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()
