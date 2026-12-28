#!/usr/bin/env python3
"""Render the two profile cards (stats and top languages) as static SVG files.

Data comes from the GitHub API. When GITHUB_TOKEN is set (the scheduled
workflow provides one) the script uses the GraphQL API; without a token it
falls back to the public REST API and shows only what REST can supply.

Writes assets/stats.svg and assets/top-langs.svg, in the tokyonight dark
palette the README used before.
"""

import json
import os
import urllib.error
import urllib.request

LOGIN = os.environ.get("STATS_LOGIN", "omarabdhkem")
TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()
OUT_DIR = os.environ.get("STATS_OUT", "assets")

BG = "#1a1b27"
TITLE = "#70a5fd"
TEXT = "#38bdae"
ICON = "#bf91f3"
FONT = "'Segoe UI', Ubuntu, 'Helvetica Neue', sans-serif"

ICONS = {
    "star": "M8 .25a.75.75 0 0 1 .673.418l1.882 3.815 4.21.612a.75.75 0 0 1 .416 1.279l-3.046 2.97.719 4.192a.751.751 0 0 1-1.088.791L8 12.347l-3.766 1.98a.75.75 0 0 1-1.088-.79l.72-4.194L.818 6.374a.75.75 0 0 1 .416-1.28l4.21-.611L7.327.668A.75.75 0 0 1 8 .25Zm0 2.445L6.615 5.5a.75.75 0 0 1-.564.41l-3.097.45 2.24 2.184a.75.75 0 0 1 .216.664l-.528 3.084 2.769-1.456a.75.75 0 0 1 .698 0l2.77 1.456-.53-3.084a.75.75 0 0 1 .216-.664l2.24-2.183-3.096-.45a.75.75 0 0 1-.564-.41L8 2.694Z",
    "commit": "M11.93 8.5a4.002 4.002 0 0 1-7.86 0H.75a.75.75 0 0 1 0-1.5h3.32a4.002 4.002 0 0 1 7.86 0h3.32a.75.75 0 0 1 0 1.5Zm-1.43-.75a2.5 2.5 0 1 0-5 0 2.5 2.5 0 0 0 5 0Z",
    "pr": "M1.5 3.25a2.25 2.25 0 1 1 3 2.122v5.256a2.251 2.251 0 1 1-1.5 0V5.372A2.25 2.25 0 0 1 1.5 3.25Zm5.677-.177L9.573.677A.25.25 0 0 1 10 .854V2.5h1A2.5 2.5 0 0 1 13.5 5v5.628a2.251 2.251 0 1 1-1.5 0V5a1 1 0 0 0-1-1h-1v1.646a.25.25 0 0 1-.427.177L7.177 3.427a.25.25 0 0 1 0-.354ZM3.75 2.5a.75.75 0 1 0 0 1.5.75.75 0 0 0 0-1.5Zm0 9.5a.75.75 0 1 0 0 1.5.75.75 0 0 0 0-1.5Zm8.25.75a.75.75 0 1 0 1.5 0 .75.75 0 0 0-1.5 0Z",
    "issue": "M8 0a8 8 0 1 1 0 16A8 8 0 0 1 8 0ZM1.5 8a6.5 6.5 0 1 0 13 0 6.5 6.5 0 0 0-13 0Z",
    "repo": "M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.249.249 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z",
}

LANG_COLORS = {
    "TypeScript": "#3178c6",
    "JavaScript": "#f1e05a",
    "HTML": "#e34c26",
    "CSS": "#563d7c",
    "Python": "#3572a5",
    "Rust": "#dea584",
    "PHP": "#4f5d95",
    "Dart": "#00b4ab",
    "Java": "#b07219",
    "Shell": "#89e051",
    "C": "#555555",
    "C++": "#f34b7d",
    "Go": "#00add8",
    "Kotlin": "#a97bff",
    "Ruby": "#701516",
    "Swift": "#f05138",
    "Vue": "#41b883",
    "Svelte": "#ff3e00",
    "SCSS": "#c6538c",
    "Jupyter Notebook": "#da5b0b",
    "C#": "#178600",
    "Lua": "#000080",
    "Makefile": "#427819",
    "Dockerfile": "#384d54",
    "Batchfile": "#c1f12e",
    "PowerShell": "#012456",
}
FALLBACK_COLORS = ["#70a5fd", "#38bdae", "#bf91f3", "#f7768e", "#9ece6a", "#e0af68"]


def esc(value):
    return (
        str(value)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def fmt(number):
    return f"{number:,}"


def request(url, data=None):
    req = urllib.request.Request(url, data=data)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "profile-stats-cards")
    if TOKEN:
        req.add_header("Authorization", "Bearer " + TOKEN)
    with urllib.request.urlopen(req, timeout=45) as resp:
        return json.load(resp)


GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    name
    followers { totalCount }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      commitContributionsByRepository(maxRepositories: 100) { repository { nameWithOwner } }
    }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
  }
}
"""


def from_graphql():
    payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": LOGIN}}).encode()
    data = request("https://api.github.com/graphql", payload)
    if data.get("errors") or not data.get("data") or not data["data"].get("user"):
        raise RuntimeError("graphql: " + json.dumps(data.get("errors", "no user")))
    user = data["data"]["user"]
    contrib = user["contributionsCollection"]
    repos = user["repositories"]["nodes"]
    langs = {}
    colors = {}
    for repo in repos:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            langs[name] = langs.get(name, 0) + edge["size"]
            if edge["node"].get("color"):
                colors[name] = edge["node"]["color"]
    return {
        "name": user.get("name") or LOGIN,
        "stars": sum(r["stargazerCount"] for r in repos),
        "commits": contrib["totalCommitContributions"],
        "prs": contrib["totalPullRequestContributions"],
        "issues": contrib["totalIssueContributions"],
        "contributed": len(contrib["commitContributionsByRepository"]),
        "repos": user["repositories"]["totalCount"],
        "followers": user["followers"]["totalCount"],
        "langs": langs,
        "colors": colors,
    }


def from_rest():
    user = request("https://api.github.com/users/" + LOGIN)
    repos = request("https://api.github.com/users/%s/repos?per_page=100&type=owner" % LOGIN)
    repos = [r for r in repos if not r.get("fork")]
    langs = {}
    for repo in repos:
        try:
            sizes = request(repo["languages_url"])
        except Exception:
            continue
        for name, size in sizes.items():
            langs[name] = langs.get(name, 0) + size
    return {
        "name": user.get("name") or LOGIN,
        "stars": sum(r.get("stargazers_count", 0) for r in repos),
        "commits": None,
        "prs": None,
        "issues": None,
        "contributed": None,
        "repos": len(repos),
        "followers": user.get("followers"),
        "langs": langs,
        "colors": {},
    }


def stats_rows(data):
    rows = [("star", "Total Stars", fmt(data["stars"]))]
    if data["commits"] is not None:
        rows.append(("commit", "Total Commits", fmt(data["commits"])))
        rows.append(("pr", "Total PRs", fmt(data["prs"])))
        rows.append(("issue", "Total Issues", fmt(data["issues"])))
        rows.append(("repo", "Contributed to", fmt(data["contributed"])))
    else:
        rows.append(("repo", "Public Repos", fmt(data["repos"])))
        if data["followers"] is not None:
            rows.append(("star", "Followers", fmt(data["followers"])))
    return rows


def stats_svg(data):
    rows = stats_rows(data)
    height = 195
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="495" height="%d" '
        'viewBox="0 0 495 %d" role="img" aria-label="GitHub stats">' % (height, height),
        '<rect x="0.5" y="0.5" rx="4.5" width="494" height="%d" fill="%s"/>'
        % (height - 1, BG),
        '<g font-family="%s">' % FONT,
        '<text x="247" y="35" text-anchor="middle" fill="%s" font-size="18" '
        'font-weight="600">%s</text>' % (TITLE, esc("%s's GitHub Stats" % data["name"])),
    ]
    y = 62
    for icon, label, value in rows:
        out.append('<g transform="translate(28,%d)"><path d="%s" fill="%s"/></g>'
                   % (y, ICONS[icon], ICON))
        out.append('<text x="52" y="%d" fill="%s" font-size="14">%s</text>'
                   % (y + 13, TEXT, esc(label)))
        out.append('<text x="467" y="%d" text-anchor="end" fill="%s" font-size="14" '
                   'font-weight="600">%s</text>' % (y + 13, TEXT, esc(value)))
        y += 26
    out.append("</g>")
    out.append("</svg>")
    return "\n".join(out)


def top_languages(data, limit=6):
    langs = data["langs"]
    total = sum(langs.values())
    if not total:
        return []
    ranked = sorted(langs.items(), key=lambda item: item[1], reverse=True)[:limit]
    result = []
    for index, (name, size) in enumerate(ranked):
        color = data["colors"].get(name) or LANG_COLORS.get(name) or FALLBACK_COLORS[index % len(FALLBACK_COLORS)]
        if not color.startswith("#"):
            color = "#" + color
        result.append((name, 100.0 * size / total, color))
    return result


def langs_svg(data):
    langs = top_languages(data)
    height = 195
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="495" height="%d" '
        'viewBox="0 0 495 %d" role="img" aria-label="Most used languages">' % (height, height),
        '<rect x="0.5" y="0.5" rx="4.5" width="494" height="%d" fill="%s"/>'
        % (height - 1, BG),
        '<g font-family="%s">' % FONT,
        '<text x="247" y="35" text-anchor="middle" fill="%s" font-size="18" '
        'font-weight="600">Most Used Languages</text>' % TITLE,
    ]
    y = 62
    for name, percent, color in langs:
        out.append('<circle cx="32" cy="%d" r="5" fill="%s"/>' % (y + 5, color))
        out.append('<text x="46" y="%d" fill="%s" font-size="14">%s</text>'
                   % (y + 10, TEXT, esc(name)))
        out.append('<text x="467" y="%d" text-anchor="end" fill="%s" font-size="14" '
                   'font-weight="600">%.2f%%</text>' % (y + 10, TEXT, percent))
        y += 22
    out.append("</g>")
    out.append("</svg>")
    return "\n".join(out)


def main():
    data = None
    if TOKEN:
        try:
            data = from_graphql()
        except Exception as exc:  # noqa: BLE001
            print("graphql failed, falling back to REST: %s" % exc)
    if data is None:
        data = from_rest()
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "stats.svg"), "w", encoding="utf-8") as handle:
        handle.write(stats_svg(data) + "\n")
    with open(os.path.join(OUT_DIR, "top-langs.svg"), "w", encoding="utf-8") as handle:
        handle.write(langs_svg(data) + "\n")
    print("stars=%s repos=%s commits=%s langs=%s"
          % (data["stars"], data["repos"], data["commits"],
             ", ".join("%s %.1f%%" % (n, p) for n, p, _ in top_languages(data))))


if __name__ == "__main__":
    main()
