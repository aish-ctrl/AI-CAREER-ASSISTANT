import httpx
from backend.config import GROQ_API_KEY

GROQ_BASE = "https://api.groq.com/openai/v1"


def groq_chat(messages, model="llama-3.3-70b-versatile"):
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json",
    }
    data = {
        "model": model,
        "messages": messages,
        "temperature": 0.3,
        "max_tokens": 1024,
    }

    res = httpx.post(
        f"{GROQ_BASE}/chat/completions",
        headers=headers,
        json=data,
    )
    res.raise_for_status()
    return res.json()["choices"][0]["message"]["content"]