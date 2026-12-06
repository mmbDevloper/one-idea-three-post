#LLM provider configuration and orchestration for the one-idea-three-post application. Supports Gemini, Groq, and Nvidia providers with automatic fallback.
import os
from config import GEMINI_MODEL, GROQ_MODEL, NVIDIA_MODEL, REQUEST_TIMEOUT #import the model constants and request timeout from config.py
from prompts import SYSTEM_PROMPT, build_prompt #import the SYSTEM_PROMPT and build_prompt function from prompts.py

#function to generate social media drafts using the Gemini provider
def generate_with_gemini(idea: str, tone: str) -> tuple[str, str]:
    from google import genai
    from google.genai import types

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not configured.")
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=build_prompt(idea, tone),
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            response_mime_type="application/json",
            temperature=0.7,
        ),
    )
    if not response.text:
        raise RuntimeError("Gemini returned an empty response.")
    return response.text, GEMINI_MODEL

#function to generate social media drafts using the OpenAI-compatible providers (Groq and Nvidia)
def _generate_openai_compatible(api_key: str, model: str, base_url: str | None,
                                idea: str, tone: str) -> tuple[str, str]:
    from openai import OpenAI

    client_args = {"api_key": api_key, "timeout": REQUEST_TIMEOUT}
    if base_url:
        client_args["base_url"] = base_url
    client = OpenAI(**client_args)
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_prompt(idea, tone)},
        ],
        response_format={"type": "json_object"},
        temperature=0.7,
    )
    content = response.choices[0].message.content
    if not content:
        raise RuntimeError("Provider returned an empty response.")
    return content, model

#function to generate social media drafts using the Groq provider
def generate_with_groq(idea: str, tone: str) -> tuple[str, str]:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is not configured.")
    return _generate_openai_compatible(
        api_key, GROQ_MODEL, "https://api.groq.com/openai/v1", idea, tone
    )

#function to generate social media drafts using the Nvidia provider
def generate_with_nvidia(idea: str, tone: str) -> tuple[str, str]:
    api_key = os.getenv("NVIDIA_API_KEY")
    if not api_key:
        raise RuntimeError("NVIDIA_API_KEY is not configured.")
    return _generate_openai_compatible(api_key, NVIDIA_MODEL, None, idea, tone)
