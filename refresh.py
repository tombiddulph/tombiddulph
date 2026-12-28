"""Refresh the terminal status line and upstream PR list using public project data."""
import json
import os
import re
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.etree import ElementTree
from xml.sax.saxutils import escape

README = Path(__file__).with_name("README.md")
BANNER = Path(__file__).with_name("terminal.svg")


def fetch(url):
    headers = {"User-Agent": "tombiddulph-profile"}
    if url.startswith("https://api.github.com/") and os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urlopen(Request(url, headers=headers), timeout=15) as response:
        return json.load(response)


def upstream():
    query = "author:tombiddulph is:public is:pr is:merged -user:tombiddulph"
    rows = {}
    for page in range(1, 11):
        params = urlencode({"q": query, "per_page": 100, "page": page})
        result = fetch("https://api.github.com/search/issues?" + params)
        if result["incomplete_results"]:
            raise ValueError("Incomplete GitHub search")
        for item in result["items"]:
            url = item["html_url"]
            match = re.fullmatch(r"https://github.com/([\w.-]+)/([\w.-]+)/pull/(\d+)", url)
            if not match or match[1].lower() == "tombiddulph":
                raise ValueError("Unexpected upstream link")
            merged = item["pull_request"]["merged_at"]
            rows[url] = (merged, f"{match[1]}/{match[2]}#{match[3]}", item["title"])
        if rows and len(rows) == result["total_count"]:
            rows = {url: row for url, row in rows.items()
                    if not url.lower().startswith("https://github.com/cleavera/canola/pull/")}
            if not rows:
                raise ValueError("No featured upstream PRs found")
            return sorted(rows.items(), key=lambda row: row[1][0], reverse=True)
        if len(result["items"]) < 100:
            break
    raise ValueError("Could not retrieve all upstream PRs")


def contributions(prs):
    before, start, rest = README.read_text(encoding="utf-8").partition("<!-- upstream:start -->")
    _, end, after = rest.partition("<!-- upstream:end -->")
    if not start or not end:
        raise ValueError("Missing contribution markers")
    lines = []
    for url, (merged, label, title) in prs:
        clean = escape(" ".join(title.split()))
        clean = re.sub(r"([\\*_`~\[\]|])", r"\\\1", clean)
        lines.append(f"- {merged[:10]} · [{label}]({url}) — {clean}")
    return before + start + "\n" + "\n".join(lines) + "\n" + end + after


def activity(prs):
    release = fetch("https://api.github.com/repos/tombiddulph/servicebus-lite/releases/latest")
    tag = release["tag_name"]
    if not re.fullmatch(r"v?[0-9]+(?:[.][0-9]+){1,3}", tag):
        raise ValueError("Expected a stable release tag")

    search = fetch("https://azuresearch-usnc.nuget.org/query?q=packageid:ServiceBusLite&prerelease=true")
    package = next(p for p in search["data"] if p["id"].lower() == "servicebuslite")
    downloads = int(package["totalDownloads"])

    line = f"servicebus-lite {tag}  ·  {downloads:,} NuGet downloads"
    repo, number = prs[0][1][1].split("/")[1].split("#")
    short = {"opentelemetry-collector-contrib": "otelcol"}.get(repo, repo)
    suffix = f"  ·  PR {short}#{number}"
    if len(line + suffix) <= 76:
        line += suffix
    return line


def refresh():
    original = BANNER.read_text(encoding="utf-8")
    prs = upstream()
    readme = contributions(prs)
    line = escape(activity(prs))
    updated, count = re.subn(r'(?<=id="activity">)[^<]*', lambda _: line, original)
    if count != 1 or len(line) > 76:
        raise ValueError("Check the banner layout")
    ElementTree.fromstring(updated)
    README.write_text(readme, encoding="utf-8")
    BANNER.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    refresh()
