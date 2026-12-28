"""Refresh the terminal status line using public project data."""
import json
import os
import re
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.etree import ElementTree
from xml.sax.saxutils import escape

BANNER = Path(__file__).with_name("terminal.svg")


def fetch(url):
    headers = {"User-Agent": "tombiddulph-profile"}
    if url.startswith("https://api.github.com/") and os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urlopen(Request(url, headers=headers), timeout=15) as response:
        return json.load(response)


def activity():
    release = fetch("https://api.github.com/repos/tombiddulph/servicebus-lite/releases/latest")
    tag = release["tag_name"]
    if not re.fullmatch(r"v?[0-9]+(?:[.][0-9]+){1,3}", tag):
        raise ValueError("Expected a stable release tag")

    search = fetch("https://azuresearch-usnc.nuget.org/query?q=packageid:ServiceBusLite&prerelease=true")
    package = next(p for p in search["data"] if p["id"].lower() == "servicebuslite")
    downloads = int(package["totalDownloads"])

    query = "author:tombiddulph is:public is:pr is:merged -user:tombiddulph sort:updated-desc"
    result = fetch("https://api.github.com/search/issues?" + urlencode({"q": query, "per_page": 1}))
    line = f"servicebus-lite {tag}  ·  {downloads:,} NuGet downloads"
    if result["items"]:
        pr = result["items"][0]
        repo = pr["repository_url"].split("/")[-1]
        short = {"opentelemetry-collector-contrib": "otelcol"}.get(repo, repo)
        suffix = f"  ·  PR {short}#{int(pr['number'])}"
        if len(line + suffix) <= 76:
            line += suffix
    return line


def refresh():
    original = BANNER.read_text(encoding="utf-8")
    line = escape(activity())
    updated, count = re.subn(r'(?<=id="activity">)[^<]*', lambda _: line, original)
    if count != 1 or len(line) > 76:
        raise ValueError("Check the banner layout")
    ElementTree.fromstring(updated)
    BANNER.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    refresh()
