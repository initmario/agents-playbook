"""Read the author's message for one X status, excluding quoted posts and extracts."""
import html
import re
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent


@lru_cache(maxsize=None)
def messages(file):
    text = (ROOT / file).read_text(encoding="utf-8")
    header, *parts = re.split(r"^## Texto completo[^\n]*\n\n",
                               text.split("\n## Prompts,")[0], flags=re.M)
    result = {}
    for part in parts:
        if len(parts) == 1:
            url = re.search(r"\*\*Post:\*\* (\S+)", header)[1]
            date = re.search(r"\*\*Fecha:\*\* (\S+)", header)[1]
        else:
            line, part = part.split("\n\n", 1)
            date, url = line[:10], line.split(" — ")[-1]
        body = part.split("\n### Post citado")[0].strip()
        if body.startswith("**En respuesta a:**"):
            body = re.sub(r"^\*\*En respuesta a:\*\*[^\n]*\n+(?:>[^\n]*\n)*", "", body).strip()
        result[url] = (date, body)
    return result


def source(handle, filename, status):
    file = f"posts/{handle}/{filename}"
    url = f"https://x.com/{handle}/status/{status}"
    if url not in messages(file):
        raise ValueError(f"{url} ausente en {file}")
    date, _ = messages(file)[url]
    return dict(handle=handle, file=file, url=url, date=date, month=date[:7], status=status)


def must_contain(item, quote):
    body = messages(item["file"])[item["url"]][1]
    if not quote.strip() or quote not in body:
        raise ValueError(f'Cita fuera del mensaje {item["url"]}: {quote[:120]}')


def links(item):
    url, handle, date = item["url"], item["handle"], item["date"]
    reader = f'leer.html?f={item["file"]}&amp;id={item["status"]}'
    return (f'<a href="{html.escape(url)}" target="_blank" rel="noopener noreferrer">'
            f'@{handle} · {date}</a> <a href="{reader}">Leer aquí</a>')


def sources_html(items):
    return '<div class="sources">' + "".join(f'<span>{links(i)}</span>' for i in items) + '</div>'
