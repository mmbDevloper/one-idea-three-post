import generator

VALID = '{"linkedin":"A post.","x":"Short post.","instagram":"Caption #tag"}'

def test_groq_is_used_when_gemini_fails(monkeypatch):
    def fail(*args):
        raise RuntimeError("Gemini unavailable")
    def succeed(*args):
        return VALID, "test-groq-model"

    monkeypatch.setattr(generator, "PROVIDERS", [
        ("Gemini", fail),
        ("Groq", succeed),
        ("OpenAI", fail),
    ])

    posts, provider, model, attempts = generator.generate_posts("An idea", "Friendly")
    assert provider == "Groq"
    assert model == "test-groq-model"
    assert attempts == 1
    assert posts["x"] == "Short post."
