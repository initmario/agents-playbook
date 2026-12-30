"""Check the static site, including reader URLs and the exact attribution of rendered quotes."""
from html.parser import HTMLParser
from urllib.parse import parse_qs, urlsplit

from sources import ROOT, must_contain, source


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.ids = set()
        self.links = []
        self.lessons = []
        self.quotes = []
        self.groups = [[]]
        self.current = None
        self.figures = self.markers = self.themes = 0
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_comment(self, comment):
        if comment.strip().startswith("ilustracion:"):
            self.markers += 1

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = attrs.get("class", "").split()
        if tag == "svg" and "blueprint" in classes:
            self.figures += 1
        if "theme-picker" in classes:
            self.themes += 1
        if tag in ("article", "figure"):
            self.groups.append([])
        if "id" in attrs:
            if attrs["id"] in self.ids:
                raise ValueError(f"{self.path}: id duplicado {attrs['id']}")
            self.ids.add(attrs["id"])
        for key in ("src", "href"):
            if key in attrs:
                if "data-resume" not in attrs:
                    self.lessons.append(attrs[key])
                self.links.append(attrs[key])
                self.groups[-1].append(attrs[key])
        if tag == "blockquote" or (tag == "pre" and "data-source" in attrs):
            self.current = [attrs["data-source"], "", self.groups[-1]]
            self.quotes.append(self.current)

    def handle_data(self, data):
        if self.current:
            self.current[1] += data

    def handle_endtag(self, tag):
        if tag in ("article", "figure"):
            self.groups.pop()
        if tag in ("pre", "blockquote"):
            self.current = None


def main():
    pages = {p.name: Page(p) for p in ROOT.glob("*.html")}
    local = count = 0
    readers = set()
    for name, page in pages.items():
        if page.markers > page.figures:
            raise ValueError(f"{name}: {page.markers} ideas para {page.figures} ilustraciones")
        if page.themes != 1 or "theme.js" not in page.links:
            raise ValueError(f"{name}: revisa el selector de tema")
        sources = {}
        for href in page.links:
            url = urlsplit(href)
            if url.scheme == "https":
                continue
            local += 1
            target = url.path or name
            if url.scheme or url.netloc or target.startswith("/") or not (ROOT / target).is_file():
                raise ValueError(f"{name}: ruta incorrecta {href}")
            if url.fragment and url.fragment not in pages[target].ids:
                raise ValueError(f"{name}: destino ausente {href}")
            if target == "leer.html":
                query = parse_qs(url.query)
                _, handle, file = query["f"][0].split("/")
                status = query["id"][0]
                item = source(handle, file, status)
                if item["url"] not in page.links:
                    raise ValueError(f"{name}: falta el original de {href}")
                sources[status] = item
                readers.add(href)
        for status, quote, group in page.quotes:
            item = sources[status]
            if item["url"] not in group:
                raise ValueError(f"{name}: cita sin fuente en su tarjeta {status}")
            must_contain(item, quote)
            count += 1
    for n in range(1, 31):
        if pages["plan.html"].lessons.count(f"dia-{n:02}.html") != 1:
            raise ValueError(f"Revisa el índice del día {n}")
    print(f"{sum(p.figures for p in pages.values())} figuras en {sum(p.markers for p in pages.values())} ubicaciones señaladas y sus repasos")
    print(f"{len(pages)} páginas · {local} rutas internas · {len(readers)} mensajes · {count} citas literales")


if __name__ == "__main__":
    main()
