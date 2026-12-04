"""Refresh only the BunsDev README release strip from public release metadata."""
import json
import re
import sys
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

BEGIN = "<!-- BEGIN LATEST RELEASES -->"
END = "<!-- END LATEST RELEASES -->"
ASSETS = Path("assets/profile-releases")
REPOS = (
    ("OpenCoven/coven", "coven", "Coven", False),
    ("OpenCoven/coven-cave", "cave", "Coven Cave", False),
    ("OpenCoven/chat", "chat", "Coven Chat", True),
    ("OpenCoven/coven-code", "code", "Coven Code", False),
)
TAG = re.compile(r"v?(?:0|[1-9][0-9]{0,3})(?:\.(?:0|[1-9][0-9]{0,3})){2}")
STAMP = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")


def select(repo, allow_preview, releases):
    if not isinstance(releases, list):
        raise ValueError("Release response must be a list")
    candidates = []
    for item in releases:
        if not isinstance(item, dict):
            raise ValueError("Malformed release record")
        tag = item.get("tag_name")
        if not isinstance(tag, str) or not TAG.fullmatch(tag):
            continue
        draft, preview = item.get("draft"), item.get("prerelease")
        if not isinstance(draft, bool) or not isinstance(preview, bool):
            raise ValueError("Missing release visibility flags")
        if draft or (preview and not allow_preview):
            continue
        published = item.get("published_at")
        if not isinstance(published, str) or not STAMP.fullmatch(published):
            raise ValueError("Missing release publication date")
        datetime.fromisoformat(published)
        if item.get("html_url") != f"https://github.com/{repo}/releases/tag/{tag}":
            raise ValueError("Unexpected release URL")
        candidates.append({"tag": tag, "published": published, "preview": preview})
    return max(candidates, key=lambda x: (x["published"], x["tag"]), default=None)


def splice(readme, body):
    if readme.count(BEGIN) != 1 or readme.count(END) != 1:
        raise ValueError("Expected one release marker pair")
    before, _, rest = readme.partition(BEGIN)
    if END in before or not rest.startswith("\n"):
        raise ValueError("Invalid release marker placement")
    return f"{before}{BEGIN}\n{body}\n{END}{rest.split(END, 1)[1]}"


def fetch(repo):
    url = f"https://api.github.com/repos/{repo}/releases?per_page=30"
    req = Request(url, headers={"Accept": "application/vnd.github+json",
                                "User-Agent": "BunsDev-profile-release-strip"})
    with urlopen(req, timeout=12) as res:
        raw = res.read(4 * 1024 * 1024 + 1)
        if len(raw) > 4 * 1024 * 1024:
            raise ValueError("Release response too large")
        return json.loads(raw)


def text(x, y, label, size, fill, bold=False, mono=False):
    family = "monospace" if mono else "system-ui,sans-serif"
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{650 if bold else 400}" fill="{fill}">{escape(label)}</text>')


def card(name, row, mobile, right):
    w, h = (240, 101) if mobile else (500, 95)
    x = 16 if mobile else 22
    series = name.upper()
    if row:
        version = row["tag"]
        stamp = datetime.fromisoformat(row["published"]).astimezone(timezone.utc)
        month = ("JAN","FEB","MAR","APR","MAY","JUN","JUL","AUG","SEP","OCT","NOV","DEC")[stamp.month - 1]
        foot = f"{'PREVIEW' if row['preview'] else 'STABLE'} · {month} {stamp.day:02}, {stamp.year}"
    else:
        version, foot = "View releases", "ON GITHUB"
    accent, ivory, lavender = "#9A8ECD", "#F4F1F7", "#B3A7DC"
    offset = 4 if right else .5
    fill = "#201D28" if right else "#1B1920"
    gx = w - (56 if mobile else 94)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title">
<title id="title">{escape(name)} · {escape(version)} · {escape(foot)}</title>
<rect x="{offset}" y="3.5" width="{w-4.5}" height="{h-7}" rx="{11 if mobile else 13}" fill="{fill}" stroke="#40394A"/>
<g transform="translate({gx} 17) scale({.68 if mobile else 1})" fill="none" stroke="{accent}" stroke-width="1.2" stroke-opacity=".67" stroke-linecap="round" stroke-linejoin="round">
<path d="M2 9h28l6-6h25v22H36l-6-6H2"/><circle cx="2" cy="9" r="1.8"/><circle cx="2" cy="19" r="1.8"/><circle cx="50" cy="14" r="2.5"/>
</g>
{text(x, 25, series, 13 if mobile else 12, lavender, True, True)}
{text(x, 59 if mobile else 56, version, (20 if len(version) > 13 and row else 25) if mobile else 28, ivory, True)}
{text(x, 83 if mobile else 76, foot, 12 if mobile else 12, lavender, False, True)}
</svg>
'''


def write_if_changed(path, content):
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def refresh(root, get=fetch):
    readme = root / "README.md"
    old = readme.read_text(encoding="utf-8")
    splice(old, "")
    cache = root / ASSETS / "releases.json"
    data = json.loads(cache.read_text(encoding="utf-8")) if cache.exists() else {}
    verified, failures = {}, 0
    for repo, _, _, previews in REPOS:
        try:
            row = select(repo, previews, get(repo))
        except (OSError, URLError, ValueError):
            print(f"::warning::Release lookup failed for {repo}; retaining prior data if available.")
            failures += 1
            row = data.get(repo)
            if row is not None:
                # Validate locally committed data using the same input contract.
                raw = {"tag_name": row["tag"], "draft": False, "prerelease": row["preview"],
                       "published_at": row["published"],
                       "html_url": f"https://github.com/{repo}/releases/tag/{row['tag']}"}
                row = select(repo, previews, [raw])
        if row:
            verified[repo] = row
    if failures == len(REPOS):
        return failures
    links, generated = [], {}
    for i, (repo, key, name, _) in enumerate(REPOS):
        row = verified.get(repo)
        href = f"https://github.com/{repo}/releases"
        if row:
            href += f"/tag/{row['tag']}"
            kind = "public preview" if row["preview"] else "stable"
            alt = f"{name}: {row['tag']}, {kind}, published {row['published'][:10]}."
        else:
            alt = f"{name}: view releases on GitHub."
        wide, narrow = ASSETS / f"{key}.svg", ASSETS / f"{key}-mobile.svg"
        generated[wide] = card(name, row, mobile=False, right=i % 2)
        generated[narrow] = card(name, row, mobile=True, right=i % 2)
        links.append(f'<a href="{href}"><picture><source media="(max-width: 600px)" srcset="{narrow}" />'
                     f'<img src="{wide}" width="50%" alt="{escape(alt)}" /></picture></a>')
    body = f"<p>{links[0]}{links[1]}<br />{links[2]}{links[3]}</p>"
    generated[ASSETS / "releases.json"] = json.dumps(verified, indent=2, sort_keys=True) + "\n"
    for path, content in generated.items():
        write_if_changed(root / path, content)
    write_if_changed(readme, splice(old, body))
    return failures


if __name__ == "__main__":
    failures = refresh(Path.cwd())
    sys.exit(1 if failures == len(REPOS) else 0)
