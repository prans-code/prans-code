"""Rebuild the project cards in README.md from projects.json.

The words and pictures come from projects.json. Each repo is checked on GitHub so the links stay right:
  - the app link is the repo's own About website (projects.json's "site" if it has none)
  - a repo that is private or gone gets no link to its code, and its app link stays
Only the part between the PROJECTS markers is rewritten. If GitHub can't be reached, nothing changes.

    python scripts/build_projects.py          # GITHUB_TOKEN (or GH_TOKEN) avoids GitHub's rate limit
"""
from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
CONFIG = ROOT / "projects.json"
START = "<!-- PROJECTS:START (built by scripts/build_projects.py; edit projects.json, not this part) -->"
END = "<!-- PROJECTS:END -->"


def repo_info(repo: str) -> dict | None:
    """The repo's public details, or None when it is private or gone."""
    req = urllib.request.Request("https://api.github.com/repos/" + repo, headers={
        "Accept": "application/vnd.github+json", "User-Agent": "profile-projects"})
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            info = json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise
    return None if info.get("private") else info


def card(p: dict, info: dict | None, width: str) -> str:
    code = info["html_url"] if info and p.get("code", True) else ""
    app = ((info or {}).get("homepage") or "").strip() or p.get("site", "") if p.get("app") else ""
    main_link = app or code
    image = f'<img src="assets/{p["image"]}" width="100%" alt="{escape(p["alt"])}">'
    links = []
    if app:
        links.append(f'<a href="{escape(app)}"><b>{p["app"]}</b></a>')
    if code:
        links.append(f'<a href="{escape(code)}">{"Code" if app else "<b>See the code</b>"}</a>')
    updated = ""
    if p.get("badge") and info:
        updated = (f' &nbsp;<img src="https://img.shields.io/github/last-commit/{p["repo"]}?label=updated&style=flat-square'
                   '&labelColor=111210&color=4d7c0f" align="top" alt="When it was last updated">')
    small = [p["with"]] if p.get("with") else []
    small.append(p["tools"])
    lines = [
        f'<td {width} valign="top">',
        f'<a href="{escape(main_link)}">{image}</a>' if main_link else image,
        f'<h3>{p["name"]}</h3>',
        f'<b>{p["question"]}</b><br>',
        p["text"],
        "<br><br>",
        " · ".join(links) + updated + ("<br>" if links else "") + "<sub>" + "<br>".join(small) + "</sub>",
    ]
    return "\n".join(lines + ["</td>"])


def section(group: dict, infos: dict[str, dict | None]) -> str:
    rows, row = [], []
    for p in group["projects"]:
        if p.get("wide"):
            rows.append(card(p, infos[p["repo"]], 'colspan="2"'))
            continue
        row.append(card(p, infos[p["repo"]], 'width="50%"'))
        if len(row) == 2:
            rows.append("\n".join(row))
            row = []
    if row:
        rows.append("\n".join(row))
    # One table per row: GitHub shades every second row of a longer table grey.
    tables = "\n\n".join(f"<table>\n<tr>\n{r}\n</tr>\n</table>" for r in rows)
    return f'## {group["title"]}\n\n{tables}'


def build(cfg: dict, infos: dict[str, dict | None]) -> str:
    return "\n\n".join([START, *(section(g, infos) for g in cfg["groups"]), END])


def main() -> None:
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        sys.exit("README.md has no PROJECTS markers")
    try:
        infos = {p["repo"]: repo_info(p["repo"]) for g in cfg["groups"] for p in g["projects"]}
    except (urllib.error.URLError, TimeoutError) as e:
        sys.exit(f"GitHub could not be reached, so nothing was changed: {e}")
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: build(cfg, infos), text, flags=re.S)
    if new != text:
        README.write_text(new, encoding="utf-8", newline="\n")
        print("Project cards updated")
    else:
        print("Project cards already up to date")


if __name__ == "__main__":
    main()
