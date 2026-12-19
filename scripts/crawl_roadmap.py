"""Crawl web links in docs/research/roadmap.md into chapter folders."""

import asyncio
import re
from pathlib import Path
from urllib.parse import urlsplit

from crawl4ai import AsyncWebCrawler, CrawlerRunConfig
from crawl4ai.content_filter_strategy import PruningContentFilterLXML
from crawl4ai.markdown_generation_strategy import DefaultMarkdownGenerator


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs" / "research"
LINK = re.compile(r"(?<!!)\[[^]]+\]\((https?://[^\s)]+)(?:\s+[^)]*)?\)|<(https?://[^>]+)>")
HEADING = re.compile(r"^##\s+(.+?)\s*#*\s*$")
CHAPTER = re.compile(r"^\|\s*\*\*(\d{2}\.\s+[^*]+)\*\*\s*\|")


def slug(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-") or "chapter"


def targets():
    chapter = "overview"
    seen = set()
    paths = set()
    for line in (DOCS / "roadmap.md").read_text(encoding="utf-8-sig").splitlines():
        heading = HEADING.match(line)
        if heading:
            chapter = slug(heading.group(1))
        row = CHAPTER.match(line) if chapter == "1-learning-roadmap" else None
        if row:
            folder = slug(row.group(1))
        else:
            folder = chapter
        for match in LINK.finditer(line):
            url = match.group(1) or match.group(2)
            parsed = urlsplit(url)
            if parsed.hostname in {"learning.linkedin.com"} or (
                parsed.hostname in {"linkedin.com", "www.linkedin.com"}
                and parsed.path.startswith("/learning")
            ):
                continue
            key = (folder, url)
            if key in seen:
                continue
            seen.add(key)
            name = slug(Path(parsed.path.rstrip("/")).name or parsed.hostname or "page")
            path = DOCS / folder / "resources" / f"{name}.md"
            if path in paths:
                path = path.with_name(f"{name}-{slug(parsed.hostname or 'site')}.md")
            paths.add(path)
            yield url, path


async def main():
    config = CrawlerRunConfig(
        markdown_generator=DefaultMarkdownGenerator(
            content_filter=PruningContentFilterLXML()
        )
    )
    async with AsyncWebCrawler() as crawler:
        for url, path in targets():
            if path.exists():
                print(f"SKIP {path}")
                continue
            result = await crawler.arun(url=url, config=config)
            content = result.markdown.fit_markdown if result.success and result.markdown else None
            if not content:
                print(f"FAIL {url}: {result.error_message}")
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
            print(f"OK   {path}")


if __name__ == "__main__":
    asyncio.run(main())
