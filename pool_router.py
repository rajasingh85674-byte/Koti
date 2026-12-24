import os, json, hashlib, urllib.request
from pathlib import Path

CACHE_FILE = Path(__file__).resolve().parent / "agent_workspace" / "response_cache.json"

def _load_cache() -> dict:
    if CACHE_FILE.exists():
        try:
            return json.loads(CACHE_FILE.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}

def _save_cache(data: dict) -> None:
    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    CACHE_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

def _post(url: str, headers: dict, payload: dict, timeout: int = 40) -> dict:
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", **headers},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))

def _key_pool(env_name: str) -> list[str]:
    raw = os.environ.get(env_name, "")
    return [k.strip() for k in raw.replace("\n", ",").split(",") if k.strip()]

def ask_pool(prompt: str, use_cache: bool = True) -> str:
    h = hashlib.sha256(prompt.encode("utf-8")).hexdigest()
    cache = _load_cache()
    if use_cache and h in cache:
        return "[cache]\n" + cache[h]

    errors = []

    # 1. Gemini multi-key pool
    g_model = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash").strip()
    for idx, key in enumerate(_key_pool("GEMINI_KEYS") or _key_pool("GEMINI_API_KEY"), 1):
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{g_model}:generateContent"
            data = _post(url, {"x-goog-api-key": key}, {"contents": [{"parts": [{"text": prompt}]}]})
            ans = data["candidates"][0]["content"]["parts"][0]["text"].strip()
            cache[h] = ans
            _save_cache(cache)
            return f"[gemini#{idx}]\n{ans}"
        except Exception as e:
            errors.append(f"gemini#{idx}: {e}")

    # 2. OmniRoute / OpenRouter / OpenAI-compatible endpoints
    endpoints = [
        ("omniroute", "OMNIROUTE_URL", "OMNIROUTE_KEYS", "OMNIROUTE_MODEL"),
        ("openrouter", "OPENROUTER_URL", "OPENROUTER_KEYS", "OPENROUTER_MODEL"),
    ]
    for label, u_env, k_env, m_env in endpoints:
        url = os.environ.get(u_env, "").strip()
        model = os.environ.get(m_env, "").strip()
        keys = _key_pool(k_env) or _key_pool(k_env.replace("_KEYS", "_API_KEY"))
        if not (url and model and keys):
            continue
        for idx, key in enumerate(keys, 1):
            try:
                data = _post(url, {"Authorization": f"Bearer {key}"}, {"model": model, "messages": [{"role": "user", "content": prompt}]})
                ans = data["choices"][0]["message"]["content"].strip()
                cache[h] = ans
                _save_cache(cache)
                return f"[{label}#{idx}]\n{ans}"
            except Exception as e:
                errors.append(f"{label}#{idx}: {e}")

    raise RuntimeError("Pool exhausted -> " + " | ".join(errors or ["no keys configured"]))

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print('Usage: python3 pool_router.py "<prompt>"')
        raise SystemExit(1)
    print(ask_pool(" ".join(sys.argv[1:])))
