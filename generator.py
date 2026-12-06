#handling the generation of social media posts using different providers and managing fallbacks
import logging

from providers import (
    generate_with_gemini, generate_with_groq, generate_with_nvidia
)
from validator import parse_and_validate

logger = logging.getLogger(__name__)

PROVIDERS = [
    ("Gemini", generate_with_gemini),
    ("Groq", generate_with_groq),
    ("Nvidia", generate_with_nvidia),
]

class AllProvidersFailed(RuntimeError):
    """Raised after every configured provider fails."""

def generate_posts(idea: str, tone: str):
    failures = []

    # Iterate through each provider in order and attempt to generate posts.
    for index, (provider_name, generate) in enumerate(PROVIDERS):
        try:
            logger.info("Trying %s...", provider_name)
            raw_text, model_name = generate(idea, tone)
            posts = parse_and_validate(raw_text)
            if index:
                logger.warning("Fallback successful: %s", provider_name)
            else:
                logger.info("Primary provider succeeded: %s", provider_name)
            return posts, provider_name, model_name, index
        except Exception as exc:
            message = f"{provider_name}: {type(exc).__name__}: {exc}"
            failures.append(message)
            logger.warning("%s failed. Moving to next provider.", provider_name)

    # If all providers fail, raise an exception with details of each failure.
    details = "\n".join(f"- {item}" for item in failures)
    raise AllProvidersFailed(
        "All LLM providers failed. Check API keys, model availability, quota, "
        f"network access, and logs.\n{details}"
    )
