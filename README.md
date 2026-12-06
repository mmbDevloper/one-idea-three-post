# One Idea, Three Posts

A Python CLI that turns one idea and tone into LinkedIn, X, and Instagram drafts using a three-provider LLM fallback chain.

*Gemini → Groq → Nvidia*

## Quick start (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Add API keys to `.env`, then run:

```powershell
python main.py --idea "Small improvements in website speed can improve customer experience" --tone "professional, conversational and practical"
```

The generated JSON is saved to `output/generated_posts.json`.

## Test

```powershell
pip install pytest
pytest -q
```

See [AGENTS.md](AGENTS.md) for architecture, run instructions, validation, and submission evidence.
