# app/config.py
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql://postgres:postgres@localhost:5432/devdocs"
    # Any OpenAI-compatible provider works: Groq, Google Gemini, OpenRouter, Ollama
    llm_base_url: str = "https://api.groq.com/openai/v1"
    llm_api_key: str = ""
    llm_model: str = ""  # copy a current model ID from your provider's model list
    embed_model: str = "BAAI/bge-small-en-v1.5"
    embed_cache_dir: str = ".cache/fastembed"


settings = Settings()