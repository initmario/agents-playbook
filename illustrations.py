"""Inline the technical drawings at build time, including when opened via file://."""

from html import escape
from pathlib import Path

ART = Path(__file__).resolve().parent / "illustrations"

def drawing(name: str, action: str) -> str:
    svg = (ART / f"{name}.svg").read_text(encoding="utf-8").strip()
    return (
        f'<button type="button" class="stage drawing" aria-label="{escape(action)}">'
        f'{svg}</button>'
    )


def section_intro(title: str, lead: str, illustration: str = "") -> str:
    return (
        '<div class="intro">'
        f'<h2>{escape(title)}</h2>'
        f'<p class="section-lead">{lead}</p>'
        f'{illustration}</div>'
    )
