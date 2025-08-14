from __future__ import annotations
from dateutil import parser as dateparser
from datetime import timezone
from typing import Dict, Any
from rich.text import Text

def human_when(ts: str) -> str:
    dt = dateparser.parse(ts)
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

def summarize_event(ev: Dict[str, Any]) -> Text:
    etype = ev.get("type")
    repo = ev.get("repo", {}).get("name", "unknown")
    created_at = human_when(ev["created_at"])

    t = Text()
    if etype == "PushEvent":
        commits = ev["payload"].get("commits", [])
        msg = commits[0].get("message") if commits else "(no message)"
        t.append("⇥  push ", style="bold")
        t.append(f"{repo} — {msg}")
    elif etype == "IssuesEvent":
        action = ev["payload"].get("action")
        title = ev["payload"].get("issue", {}).get("title", "")
        t.append("★  issue ", style="bold")
        t.append(f"{action} {repo} — {title}")
    elif etype == "PullRequestEvent":
        action = ev["payload"].get("action")
        title = ev["payload"].get("pull_request", {}).get("title", "")
        t.append("  pull request ", style="bold")
        t.append(f"{action} {repo} — {title}")
    elif etype == "WatchEvent":
        t.append("✱  starred ", style="bold"); t.append(repo)
    elif etype == "ForkEvent":
        t.append("  forked ", style="bold"); t.append(repo)
    elif etype == "CreateEvent":
        ref_type = ev["payload"].get("ref_type")
        ref = ev["payload"].get("ref")
        t.append("✔  created ", style="bold"); t.append(f"{ref_type} {ref or ''} in {repo}")
    elif etype == "ReleaseEvent":
        action = ev["payload"].get("action"); name = ev["payload"].get("release", {}).get("name", "")
        t.append("✈  release ", style="bold"); t.append(f"{action} {repo} — {name}")
    else:
        t.append(f"{etype} ", style="bold"); t.append(repo)

    t.append(f"  ·  {created_at}", style="dim")
    return t
