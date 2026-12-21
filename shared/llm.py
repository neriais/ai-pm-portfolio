"""Optional live-model adapter.

Every demo in this repository runs offline with no API key. This module exists so
a reader can connect a real large language model (LLM) to the same harnesses.

Status: the committed results in this repository did NOT use this adapter. It has
not been exercised against a live endpoint in this build. Check the request
format against the vendor's current API documentation before relying on it.

Usage:
    export ANTHROPIC_API_KEY=...      # never commit a key
    export LLM_MODEL=<model id from the vendor's documentation>
"""
import json
import os
import urllib.request


class LiveModelUnavailable(RuntimeError):
    pass


def complete(system: str, user: str, max_tokens: int = 600) -> str:
    key = os.environ.get("ANTHROPIC_API_KEY")
    model = os.environ.get("LLM_MODEL")
    if not key or not model:
        raise LiveModelUnavailable(
            "Set ANTHROPIC_API_KEY and LLM_MODEL to run in live mode."
        )
    body = json.dumps({
        "model": model,
        "max_tokens": max_tokens,
        "system": system,
        "messages": [{"role": "user", "content": user}],
    }).encode()
    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=body,
        headers={
            "x-api-key": key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.load(resp)
    return "".join(b.get("text", "") for b in data.get("content", []))
