from pydantic import BaseSettings

class Settings(BaseSettings):
    openai_api_key: str
    anthropic_api_key: str
    redis_url: str
    max_iterations: int = 10
    timeout_seconds: int = 300
    evaluation_strategy: str = "test_suite"
    success_criteria: str = "The agent successfully identifies and mitigates potential fraud risks in transaction data."
    on_budget_exhausted: str = "return_partial"

    class Config:
        env_file = ".env"

settings = Settings()
