#!/usr/bin/env python3
"""Generate the sitemap for the canonical, crawlable Bench entry point."""

from datetime import date
from pathlib import Path


BASE_URL = "https://bench.vijeron.com/"
SITEMAP = Path(__file__).with_name("sitemap.xml")


def main() -> None:
    SITEMAP.write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        '  <url>\n'
        f'    <loc>{BASE_URL}</loc>\n'
        f'    <lastmod>{date.today().isoformat()}</lastmod>\n'
        '  </url>\n'
        '</urlset>\n',
        encoding="utf-8",
    )
    print(f"Generated {SITEMAP.name} with one canonical URL.")


if __name__ == "__main__":
    main()
