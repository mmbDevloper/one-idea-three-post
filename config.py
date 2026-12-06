#general configuration for the one-idea-three-post application, including model selection and request timeout settings.
import os
from pathlib import Path
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

#set the output directory for generated posts
OUTPUT_DIR = BASE_DIR / "output"

# Provider order: Gemini first, then Groq, then Nvidia.
PROVIDER_ORDER = ["gemini", "groq", "nvidia"]

# Set the default model for each provider, allowing for environment variable overrides.
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
NVIDIA_MODEL = os.getenv("NVIDIA_MODEL", "nvidia/nemotron-3.5-super-vl-120b-a12b")

REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "45"))
