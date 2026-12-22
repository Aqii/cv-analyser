"""AI summary providers: Groq primary, Gemini fallback. Keys from env only."""
import json, os, urllib.request

class ProviderError(Exception):
    pass

def _post(url, payload, headers, timeout=30):
    req = urllib.request.Request(url, data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json", **headers})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read())
    except Exception as e:  # network, HTTP, decode -> caller falls back
        raise ProviderError(str(e)) from e

def groq_summary(prompt, api_key=None, _post=_post):
    key = api_key or os.environ.get("GROQ_API_KEY")
    if not key:
        raise ProviderError("GROQ_API_KEY not set")
    data = _post("https://api.groq.com/openai/v1/chat/completions",
        {"model": "llama-3.3-70b-versatile",
         "messages": [{"role": "user", "content": prompt}]},
        {"Authorization": f"Bearer {key}"})
    return data["choices"][0]["message"]["content"]

def gemini_summary(prompt, api_key=None, _post=_post):
    key = api_key or os.environ.get("GEMINI_API_KEY")
    if not key:
        raise ProviderError("GEMINI_API_KEY not set")
    data = _post("https://generativelanguage.googleapis.com/v1beta/models/"
                 "gemini-2.0-flash:generateContent",
        {"contents": [{"parts": [{"text": prompt}]}]},
        {"x-goog-api-key": key})
    return data["candidates"][0]["content"]["parts"][0]["text"]

def summarise(prompt, primary=groq_summary, fallback=gemini_summary):
    """Try Groq first; on any provider failure, retry the same prompt on Gemini."""
    try:
        return {"provider": "groq", "text": primary(prompt)}
    except ProviderError:
        return {"provider": "gemini", "text": fallback(prompt)}
