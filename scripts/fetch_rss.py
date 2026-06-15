#!/usr/bin/env python3
"""Fetch recent items from the RSS/Atom feeds listed in a weekly-news-seo config.

Standard library only — no pip install required. Reads `rss_feeds` from the
config YAML, downloads each feed, and prints items published within the last
N days as a JSON array on stdout.

Usage:
    python3 scripts/fetch_rss.py --config config/config.yaml --days 7

Each emitted item: {title, link, published, source, summary}

The YAML reader is intentionally tiny (handles the simple list-of-strings
`rss_feeds:` block this skill's template uses). If you maintain a more complex
config, install PyYAML and swap in `yaml.safe_load`.
"""

import argparse
import json
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from xml.etree import ElementTree as ET


def load_feeds(config_path):
    """Extract the rss_feeds list from the config without a YAML dependency."""
    feeds = []
    in_block = False
    with open(config_path, "r", encoding="utf-8") as fh:
        for raw in fh:
            line = raw.rstrip("\n")
            stripped = line.strip()
            if stripped.startswith("#") or not stripped:
                continue
            # Enter the rss_feeds: block.
            if re.match(r"^rss_feeds\s*:", line):
                in_block = True
                continue
            if in_block:
                # A new top-level key (no leading space, ends with ':') ends the block.
                if re.match(r"^\S.*:", line):
                    in_block = False
                    continue
                m = re.match(r"^\s*-\s*(.+)$", line)
                if m:
                    url = m.group(1).strip().strip("'\"")
                    if url:
                        feeds.append(url)
    return [f for f in feeds if f.startswith("http")]


def parse_date(text):
    if not text:
        return None
    text = text.strip()
    # RFC 822 (RSS)
    try:
        return parsedate_to_datetime(text)
    except (TypeError, ValueError):
        pass
    # ISO 8601 (Atom)
    try:
        cleaned = text.replace("Z", "+00:00")
        return datetime.fromisoformat(cleaned)
    except ValueError:
        return None


def strip_html(text):
    if not text:
        return ""
    text = re.sub(r"<[^>]+>", "", text)
    return re.sub(r"\s+", " ", text).strip()


def tag_name(elem):
    return elem.tag.split("}")[-1]  # drop namespace


def parse_feed(xml_bytes, source_url):
    items = []
    try:
        root = ET.fromstring(xml_bytes)
    except ET.ParseError as exc:
        print(f"warn: could not parse {source_url}: {exc}", file=sys.stderr)
        return items

    # Source title (channel/feed title).
    source_title = source_url
    for elem in root.iter():
        if tag_name(elem) == "title" and elem.text:
            source_title = elem.text.strip()
            break

    for entry in root.iter():
        name = tag_name(entry)
        if name not in ("item", "entry"):
            continue
        data = {"title": "", "link": "", "published": "", "summary": ""}
        for child in entry:
            cname = tag_name(child)
            if cname == "title" and child.text:
                data["title"] = child.text.strip()
            elif cname == "link":
                href = child.get("href")
                if href:
                    data["link"] = href.strip()
                elif child.text:
                    data["link"] = child.text.strip()
            elif cname in ("pubDate", "published", "updated") and child.text and not data["published"]:
                data["published"] = child.text.strip()
            elif cname in ("description", "summary", "content") and child.text and not data["summary"]:
                data["summary"] = strip_html(child.text)[:500]
        data["source"] = source_title
        items.append(data)
    return items


def main():
    ap = argparse.ArgumentParser(description="Fetch recent RSS/Atom items for weekly-news-seo.")
    ap.add_argument("--config", required=True, help="Path to config.yaml")
    ap.add_argument("--days", type=int, default=7, help="Look-back window in days (default 7)")
    ap.add_argument("--timeout", type=int, default=20, help="Per-feed fetch timeout in seconds")
    args = ap.parse_args()

    feeds = load_feeds(args.config)
    if not feeds:
        print("error: no rss_feeds found in config (expected an `rss_feeds:` list)", file=sys.stderr)
        sys.exit(1)

    cutoff = datetime.now(timezone.utc) - timedelta(days=args.days)
    results = []

    for url in feeds:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "weekly-news-seo/1.0"})
            with urllib.request.urlopen(req, timeout=args.timeout) as resp:
                xml_bytes = resp.read()
        except Exception as exc:  # noqa: BLE001 - report and continue
            print(f"warn: failed to fetch {url}: {exc}", file=sys.stderr)
            continue

        for item in parse_feed(xml_bytes, url):
            dt = parse_date(item["published"])
            if dt is not None:
                if dt.tzinfo is None:
                    dt = dt.replace(tzinfo=timezone.utc)
                if dt < cutoff:
                    continue
                item["published"] = dt.isoformat()
            results.append(item)

    # Newest first; undated items sink to the bottom.
    results.sort(key=lambda x: x["published"] or "", reverse=True)
    print(json.dumps(results, indent=2, ensure_ascii=False))
    print(f"\nfetched {len(results)} item(s) from {len(feeds)} feed(s) in the last {args.days} day(s)",
          file=sys.stderr)


if __name__ == "__main__":
    main()
