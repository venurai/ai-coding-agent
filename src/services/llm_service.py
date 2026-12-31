from functools import lru_cache

from langchain_openai import ChatOpenAI

from src.config.settings import get_settings


@lru_cache(maxsize=1)
def get_llm() -> ChatOpenAI:
    """
    Create and cache the shared OpenAI chat model instance.
    """

    settings = get_settings()

    if not settings.openai_api_key:
        raise ValueError(
            "OPENAI_API_KEY is missing. "
            "Please configure it in your .env file."
        )

    return ChatOpenAI(
        model=settings.openai_model,
        api_key=settings.openai_api_key,
    )