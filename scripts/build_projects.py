"""Rebuild the Projects table in README.md from each repo's own details.

For every repo in projects.json (in that order):
  - name: the first "# " heading of its README (cut at the first colon if it is long)
  - question: its About description
  - live link: its About website; with none, a link to the repo
Extras that a repo cannot say about itself (the link label, a short note, "team project")
come from projects.json. Only the part between the PROJECTS markers is rewritten.

    python scripts/build_projects.py          # needs GITHUB_TOKEN (or GH_TOKEN) for the API
"""
from __future__ import annotations

import base64
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
CONFIG = ROOT / "projects.json"
START, END = "<!-- PROJECTS:START (built by scripts/build_projects.py; edit the repos, not this table) -->", "<!-- PROJECTS:END -->"
MAX_NAME = 45


def api(path: str) -> dict:
    req = urllib.request.Request("https://api.github.com/" + path, headers={
        "Accept": "application/vnd.github+json", "User-Agent": "profile-projects-table"})
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def plain(s: str) -> str:
    """Markdown heading to plain text: drop emphasis, links and stray pipes."""
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"[*_`]", "", s)
    return s.replace("|", "/").strip()


def name_of(repo: str, fallback: str) -> str:
    try:
        text = base64.b64decode(api(f"repos/{repo}/readme")["content"]).decode("utf-8", "replace")
    except Exception:
        return fallback
    m = re.search(r"^#\s+(.+)$", text, re.M)
    if not m:
        return fallback
    name = plain(m.group(1))
    if len(name) > MAX_NAME and ":" in name:
        name = name.split(":", 1)[0].strip()
    return name or fallback


def row(p: dict) -> str:
    repo = p["repo"]
    try:
        info = api(f"repos/{repo}")
    except Exception:
        # Private repo (or unreachable): show it without links until it is public.
        team = " (team project)" if p.get("team") else ""
        return f"| **{p.get('name', repo.split('/')[1])}**{team} | {plain(p.get('description', ''))} | {p.get('private_note', 'Private for now')} |"
    url = info["html_url"]
    name = name_of(repo, info["name"])
    question = plain(p.get("description") or info.get("description") or "")
    home = (info.get("homepage") or "").strip()
    live = f"[{p.get('link_label', 'Site')}]({home})" if home else f"[Repo]({url})"
    if p.get("note"):
        live += " · " + p["note"]
    # Small badge showing how long ago the repo last changed (the daily jobs keep it fresh).
    live += f" <br>![updated](https://img.shields.io/github/last-commit/{repo}?label=updated&style=flat-square&labelColor=1a1a1a&color=2ea043)"
    team = " (team project)" if p.get("team") else ""
    return f"| **[{name}]({url})**{team} | {question} | {live} |"


def main() -> None:
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    rows = [row(p) for p in cfg["projects"]]
    table = "\n".join([START, "| Project | Question | Live |", "|---|---|---|", *rows, END])
    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        sys.exit("README.md has no PROJECTS markers")
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: table, text, flags=re.S)
    if new != text:
        README.write_text(new, encoding="utf-8", newline="\n")
        print("Projects table updated")
    else:
        print("Projects table already up to date")


if __name__ == "__main__":
    main()
