from __future__ import annotations
import os
import httpx
from typing import Any, Dict, List, Optional

GITHUB_API = "https://api.github.com"


def _auth_headers() -> Dict[str, str]:
    token = os.getenv("GITHUB_TOKEN")
    return {"Authorization": f"Bearer {token}"} if token else {}


def client() -> httpx.Client:
    return httpx.Client(base_url=GITHUB_API, headers=_auth_headers(), timeout=10.0)


def list_user_events(username: str, per_page: int = 30, page: int = 1) -> List[Dict[str, Any]]:
    with client() as c:
        r = c.get(f"/users/{username}/events", params={"per_page": per_page, "page": page})
        r.raise_for_status()
        return r.json()


def github_rate_info(resp: httpx.Response) -> Dict[str, Optional[str]]:
    return {
        "limit": resp.headers.get("x-ratelimit-limit"),
        "remaining": resp.headers.get("x-ratelimit-remaining"),
        "reset": resp.headers.get("x-ratelimit-reset"),
    }
