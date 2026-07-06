from pydantic import BaseSettings

class Settings(BaseSettings):
    openai_api_key: str
    anthropic_api_key: str
    redis_url: str

    class Config:
        env_file = ".env"

settings = Settings()
