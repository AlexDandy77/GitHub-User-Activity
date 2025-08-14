# gh-activity — GitHub User Activity CLI (Python)

A tiny, friendly command‑line tool that prints a GitHub user’s recent public activity as a readable timeline (https://roadmap.sh/projects/github-user-activity).

> Built with **Python 3.10+**, **Typer** (CLI), **httpx** (HTTP), **Rich** (pretty output), and **python-dateutil** (time parsing).

---

## ✨ Features
- Fetches recent public events via GitHub REST API (`/users/{username}/events`)
- Clear, colorized one‑line summaries (pushes, PRs, issues, stars, forks, releases, create events)
- Pagination and per‑page limits
- Graceful messages when no events are found
- Optional token auth via `GITHUB_TOKEN` to avoid rate limits

> Note: unauthenticated requests are limited by GitHub; set a token for smoother use.

---

## 🚀 Quickstart

### 1) Clone & enter
```bash
git clone <your-fork-or-repo-url> gh-activity
cd gh-activity
```

### 2) Create a virtualenv & install
```bash
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows (PowerShell):
# .venv\Scripts\Activate.ps1

pip install -e .
```

If you prefer not to clone: `pipx install .` works too (from the repo root).

### 3) (Optional) Set your GitHub token
Create a classic or fine‑grained token in GitHub, then:
```bash
export GITHUB_TOKEN=ghp_your_token_here          # macOS/Linux
# or on Windows (PowerShell):
# setx GITHUB_TOKEN "ghp_your_token_here"
```

### 4) Run
```bash
gh-activity activity octocat
```

---

## 🧰 Usage

```bash
gh-activity activity [OPTIONS] USERNAME
```

**Options**
- `-n, --limit INTEGER`  Max events to show (1..100). Default: `30`
- `-p, --page INTEGER`   Results page for pagination. Default: `1`

**Examples**
```bash
# Show latest 30 events
gh-activity activity torvalds

# Fetch more events on the first page (max 100)
gh-activity activity octocat -n 100

# Go deeper in time using pagination
gh-activity activity octocat -n 100 -p 2
```

**Sample output**
```
┌ GitHub activity for octocat ┐
 -    push octo-org/example — Fix parser for edge cases  ·  2025-08-14 08:12 UTC
 -    PR opened octo-org/example — Add auth middleware   ·  2025-08-13 17:25 UTC
 -    starred psf/requests                               ·  2025-08-13 10:03 UTC
 -    issue opened octo-org/docs — Typo in README        ·  2025-08-12 12:44 UTC
```

> If your terminal shows odd squares for icons, don’t worry — everything still works. You can later swap icons for plain text if you prefer.

---

## ⚙️ Configuration

- **Authentication**: If `GITHUB_TOKEN` is set, requests include `Authorization: Bearer <token>`.
- **Rate limits**: Without a token, GitHub applies low hourly limits. A token greatly reduces 403 “rate limit exceeded” errors.
- **Timeouts**: The client uses a sensible default timeout (20s).

---

## 🗂 Project structure
```
gh_activity/
  __init__.py
  api.py            # HTTP client and API calls
  formatters.py     # Event-to-human line mapping
  cli.py            # Typer CLI entry points
pyproject.toml      # package metadata and console script
README.md
```

---

## 🛡 Error handling & troubleshooting

- **404 Not Found**: Check the username spelling.
- **403 Rate limited**: Set `GITHUB_TOKEN` or try again later.
- **No events shown**: The user might have no *public* recent events; try a different username or another page.

---

## 🧪 Tests (optional)
If you add tests:
```bash
pip install pytest respx
pytest -q
```
Use `respx` to mock `httpx` responses and add snapshot tests for `formatters.summarize_event()`.

---

## 🗺 Roadmap / nice-to-haves
- Filters: `--type push|issues|pr|...`
- JSON mode: `--json` to dump raw events
- Friendly local timezone display
- Rate-limit backoff & header-based reset hints
- TUI mode with scroll/search (e.g., `textual`)
- GraphQL version to reduce round trips

---

## 💡 Contributing
Issues/PRs are welcome. Please keep the CLI fast, dependency-light, and user-friendly.

---

## 📄 License
MIT — see `LICENSE` for details.
