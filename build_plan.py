#!/usr/bin/env python3
"""Render plan-30-dias/*.md into plan pages and fail if a copied quote is missing."""

from __future__ import annotations

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PLAN = ROOT / "plan-30-dias"
FENCE = re.compile(r"```text\n(.*?)```", re.S)
FILE_RE = re.compile(r"`(posts/[^`]+)`")
STATUS_RE = re.compile(r"https://x\.com/[^/\s]+/status/(\d+)")


def inline(text: str) -> str:
    text = html.escape(text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    def md_link(match: re.Match[str]) -> str:
        href = match.group(2)
        if href.endswith(".md") and href.startswith("dia-"):
            href = href[:-3] + ".html"
        return f'<a href="{html.escape(href, quote=True)}">{match.group(1)}</a>'

    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", md_link, text)
    text = re.sub(
        r"<code>(posts/[^<]+\.md)</code>",
        lambda m: f'<a href="leer.html?f={html.escape(m.group(1), quote=True)}">Archivo .md</a>',
        text,
    )
    text = re.sub(
        r'(?<!href=")(https://[^\s<]+)',
        r'<a href="\1" target="_blank" rel="noopener noreferrer">\1</a>',
        text,
    )
    return text


def render_md(src: str) -> str:
    parts: list[str] = []
    lines = src.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            block = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                block.append(lines[i])
                i += 1
            quote = "\n".join(block)
            parts.append(
                '<div class="prompt"><div class="prompt-bar"><span>Copia esto</span>'
                '<button class="copy" type="button" data-copy>Copiar</button></div>'
                f"<pre>{html.escape(quote)}</pre></div>"
            )
            i += 1
            continue
        if line.startswith("# "):
            parts.append(f"<h1>{inline(line[2:])}</h1>")
        elif line.startswith("## "):
            parts.append(f"<h2>{inline(line[3:])}</h2>")
        elif line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline(lines[i][2:])}</li>")
                i += 1
            parts.append("<ul>" + "".join(items) + "</ul>")
            continue
        elif re.match(r"\d+\. ", line):
            items = []
            while i < len(lines) and re.match(r"\d+\. ", lines[i]):
                items.append(f"<li>{inline(re.sub(r'^\d+\. ', '', lines[i]))}</li>")
                i += 1
            parts.append("<ol>" + "".join(items) + "</ol>")
            continue
        elif line.strip():
            parts.append(f"<p>{inline(line)}</p>")
        i += 1
    return "\n".join(parts)


def verify_day(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    files = FILE_RE.findall(text)
    quotes = FENCE.findall(text)
    if not files or not quotes:
        raise SystemExit(f"{path.name} is missing a source file or a quote")
    bodies = []
    for file in files:
        source = ROOT / file
        if not source.exists():
            raise SystemExit(f"missing {file}")
        bodies.append(source.read_text(encoding="utf-8"))
    joined = "\n".join(bodies)
    for quote in quotes:
        quote = quote.strip("\n")
        if quote not in joined:
            raise SystemExit(f"quote in {path.name} not found in cited files:\n{quote[:180]}")
    for status in STATUS_RE.findall(text):
        if status not in joined and status not in text:
            raise SystemExit(f"status {status} missing")
        if not any(status in body for body in bodies):
            raise SystemExit(f"status {status} not in cited files of {path.name}")


def page(title: str, body: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <link rel="stylesheet" href="styles.css">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
</head>
<body>
  <main class="wrap plan">
    <p><a href="index.html">Volver a la guía</a> · <a href="plan.html">Plan de 30 días</a></p>
    {body}
  </main>
  <script src="app.js"></script>
</body>
</html>
"""


def main() -> None:
    days = sorted(PLAN.glob("dia-*.md"))
    if len(days) != 30:
        raise SystemExit(f"expected 30 day files, found {len(days)}")
    for day in days:
        verify_day(day)
        html_name = day.stem + ".html"
        source = day.read_text(encoding="utf-8")
        title = source.splitlines()[0].removeprefix("# ").strip()
        (ROOT / html_name).write_text(page(title, render_md(source)), encoding="utf-8")
    readme = (PLAN / "README.md").read_text(encoding="utf-8")
    body = render_md(readme)
    links = "".join(
        f'<li><a href="{day.stem}.html">{html.escape(day.read_text(encoding="utf-8").splitlines()[0].removeprefix("# ").strip())}</a></li>'
        for day in days
    )
    (ROOT / "plan.html").write_text(
        page("Plan de 30 días", body + "<h2>Días</h2><ol class=\"days\">" + links + "</ol>"),
        encoding="utf-8",
    )
    print("wrote plan.html and 30 day pages")


if __name__ == "__main__":
    main()
