"""A tiny stdlib-based HTTP client for simple service-to-service calls.

This intentionally uses only the standard library to avoid adding dependencies for dev-story.
It supports a simple GET wrapper with timeout and basic header propagation.
"""
from typing import Dict, Any, Optional
import urllib.request
import urllib.error
import json

DEFAULT_TIMEOUT = 2


def get(url: str, headers: Optional[Dict[str, str]] = None, timeout: int = DEFAULT_TIMEOUT) -> Dict[str, Any]:
    req = urllib.request.Request(url, headers=headers or {}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read()
            content = body.decode("utf8")
            try:
                return {"status": r.getcode(), "json": json.loads(content)}
            except Exception:
                return {"status": r.getcode(), "text": content}
    except urllib.error.HTTPError as he:
        return {"status": he.code, "error": str(he)}
    except Exception as e:
        return {"status": 0, "error": str(e)}
