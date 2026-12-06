# One Idea, Three Posts

## What this project does
A command-line Python application that accepts one content idea and a tone, then generates:
- `linkedin`: professional post with a few short paragraphs
- `x`: concise post containing fewer than 280 characters
- `instagram`: caption that includes relevant hashtags

The output is saved as structured JSON.

## LLM providers and fallback
The application tries providers in this order:
1. Google Gemini (primary)
2. Groq (first fallback)
3. Nvidia (second fallback)

If a provider is unavailable, its API key is missing, the request fails, or its response fails JSON/content validation, the application logs the failure and tries the next provider. If all three fail, it reports the errors.

## Models
Model IDs are configurable through environment variables in `.env`. Defaults are examples and can be changed to models enabled for the relevant API account:
- Gemini: `gemini-3.8-flash`
- Groq: `openai/gpt-oss-20b`
- Nvidia: `nvidia/nemotron-3.5-super-vl-120b-a12b`

## Setup
1. Install Python 3.10 or newer.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env`.
5. Add API keys from Google AI Studio, Groq Console, and Nvidia Platform.

Never commit `.env` or API keys.

## Run
```bash
python main.py --idea "Small improvements in website speed can improve customer experience" --tone "professional, conversational and practical"
```

Optional output path:
```bash
python main.py --idea "..." --tone "friendly" --output output/my_posts.json
```

## Test
```bash
pip install pytest
pytest -q
```

## Validation
The application verifies:
- JSON parses successfully.
- Exactly three required fields exist: `linkedin`, `x`, and `instagram`.
- Each field contains non-empty text.
- X contains fewer than 280 characters (279 maximum).
- Instagram includes at least one hashtag.

## Main files
- `main.py`: CLI arguments and output writing
- `generator.py`: fallback orchestration
- `providers.py`: Gemini, Groq, and Nvidia API adapters
- `prompts.py`: shared system prompt and user prompt
- `validator.py`: JSON and platform validation
- `config.py`: model and runtime configuration

## Evidence to capture for submission
Capture one complete terminal run showing the input command, provider used, generated LinkedIn/X/Instagram drafts, X character count, and saved JSON path. Run at least three different idea/tone combinations. Also capture a fallback test if possible, with Gemini deliberately unavailable and Groq succeeding.

## Security
API keys must be stored in `.env`, which is excluded by `.gitignore`. Never paste keys into source files, screenshots, workflow exports, or Git history.
