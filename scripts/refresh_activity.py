#!/usr/bin/env python3
"""Fetch a deterministic public repository snapshot; preserve prior data on failure."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

API = "https://api.github.com"
API_VERSION = "2026-03-10"


def fetch_repositories(username: str, token: str | None = None) -> list[dict]:
    """Get every public owned repository. Never return an incomplete page set."""
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "mateocabanal-profile-activity",
        "X-GitHub-Api-Version": API_VERSION,
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    repositories = {}
    for page in range(1, 101):
        query = urlencode({"type": "owner", "sort": "pushed", "direction": "desc",
                           "per_page": 100, "page": page})
        request = Request(f"{API}/users/{quote(username, safe='')}/repos?{query}",
                          headers=headers)
        with urlopen(request, timeout=30) as response:
            payload = json.load(response)
        if not isinstance(payload, list):
            raise ValueError("GitHub returned an unexpected repository response")
        for repo in payload:
            if not isinstance(repo, dict) or not isinstance(repo.get("id"), int):
                raise ValueError("GitHub returned an invalid repository entry")
            repositories[repo["id"]] = repo
        if len(payload) < 100:
            return list(repositories.values())
    raise ValueError("Repository pagination exceeded 100 pages; refusing partial data")


def summarize(username: str, repositories: list[dict], limit: int = 3) -> dict:
    """The count includes archived repos; the recent-push list excludes them."""
    owned = []
    for repo in repositories:
        owner = repo.get("owner")
        if not isinstance(owner, dict) or not isinstance(owner.get("login"), str):
            raise ValueError("Repository owner missing from response")
        if not isinstance(repo.get("private"), bool) or not isinstance(repo.get("fork"), bool):
            raise ValueError("Repository visibility or fork status missing")
        if owner["login"].casefold() != username.casefold() or repo["private"] or repo["fork"]:
            continue
        name = repo.get("name")
        if not isinstance(name, str) or not name:
            raise ValueError("Repository name missing")
        if name.casefold() == username.casefold():
            continue  # The profile's own automated commits must not feed the panel.
        owned.append(repo)

    recent = []
    for repo in owned:
        if repo.get("archived") or repo.get("disabled") or not repo.get("pushed_at"):
            continue
        pushed = repo["pushed_at"]
        parsed = datetime.fromisoformat(pushed.replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            raise ValueError("Repository push time has no timezone")
        language = repo.get("language")
        if language is not None and not isinstance(language, str):
            raise ValueError("Unexpected repository language")
        recent.append({
            "name": repo["name"],
            "url": f"https://github.com/{quote(repo['owner']['login'], safe='')}/{quote(repo['name'], safe='')}",
            "language": language,
            "pushed_at": parsed.astimezone(timezone.utc).isoformat().replace("+00:00", "Z"),
        })
    recent.sort(key=lambda repo: (repo["pushed_at"], repo["name"].casefold()), reverse=True)
    return {
        "schema_version": 1,
        "username": username,
        "public_originals": len(owned),
        "scope": "Public owned repositories; forks and profile repository excluded.",
        "recent_pushes": recent[:limit],
    }


def write_if_changed(path: Path, snapshot: dict) -> bool:
    """Atomically replace data only after complete fetch and validation."""
    content = json.dumps(snapshot, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                         prefix=f".{path.name}.", delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(content)
        temporary.replace(path)
    finally:
        if temporary and temporary.exists():
            temporary.unlink()
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--username", default="mateocabanal")
    parser.add_argument("--output", type=Path, default=Path("data/activity.json"))
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}", args.username):
        parser.error("Expected a GitHub username")
    try:
        snapshot = summarize(args.username, fetch_repositories(args.username, os.getenv("GITHUB_TOKEN")))
        changed = write_if_changed(args.output, snapshot)
    except (HTTPError, URLError, TimeoutError, ValueError, OSError) as error:
        detail = f"HTTP {error.code}" if isinstance(error, HTTPError) else str(error)
        print(f"Activity refresh failed: {detail}. Prior snapshot retained.", file=sys.stderr)
        return 1
    print("Activity snapshot updated." if changed else "Activity snapshot unchanged.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
