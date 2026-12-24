import asyncio
import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


API_URL = "https://openrouter.ai/api/v1/chat/completions"
MAX_HISTORY_MESSAGES = 10
MAX_MESSAGE_LENGTH = 4000


class OpenRouterError(Exception):
    pass


def _request_completion(messages: list[dict[str, str]]) -> str:
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise OpenRouterError("OPENROUTER_API_KEY sozlanmagan.")

    payload = json.dumps(
        {
            "model": os.getenv("OPENROUTER_MODEL", "openrouter/auto"),
            "messages": messages,
            "max_tokens": 1200,
        }
    ).encode("utf-8")
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    site_url = os.getenv("OPENROUTER_SITE_URL")
    app_name = os.getenv("OPENROUTER_APP_NAME")
    if site_url:
        headers["HTTP-Referer"] = site_url
    if app_name:
        headers["X-Title"] = app_name

    request = Request(API_URL, data=payload, headers=headers, method="POST")
    try:
        with urlopen(request, timeout=45) as response:
            data = json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        if error.code == 401:
            raise OpenRouterError("OpenRouter API kaliti noto‘g‘ri yoki faol emas.") from error
        if error.code == 429:
            raise OpenRouterError("OpenRouter so‘rov limiti tugadi. Birozdan keyin urinib ko‘ring.") from error
        raise OpenRouterError(f"OpenRouter so‘rovi xato bilan tugadi (HTTP {error.code}).") from error
    except (URLError, TimeoutError, OSError) as error:
        raise OpenRouterError("OpenRouter bilan bog‘lanib bo‘lmadi. Keyinroq urinib ko‘ring.") from error
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise OpenRouterError("OpenRouter javobini o‘qib bo‘lmadi.") from error

    try:
        content = data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as error:
        raise OpenRouterError("OpenRouter javobida matn topilmadi.") from error
    if not isinstance(content, str) or not content.strip():
        raise OpenRouterError("OpenRouter bo‘sh javob qaytardi.")
    return content.strip()[:MAX_MESSAGE_LENGTH]


async def ask_openrouter(messages: list[dict[str, str]]) -> str:
    return await asyncio.to_thread(_request_completion, messages)
