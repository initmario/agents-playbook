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


def simulator(name: str) -> str:
    specs = {
        "empieza": (
            "¿Qué debe hacer el buscador?",
            "Quieres encontrar «Café» aunque escribas «cafe».",
            ("Pedido vago", "Pedido preciso"),
            '<label class="query">Buscar <input type="search" value="cafe" maxlength="12" spellcheck="false" autocomplete="off"></label>'
            '<button type="button" data-sample="café">café</button><button type="button" data-sample="te">te</button>',
        ),
        "verificar": (
            "¿Quién descubre el fallo?",
            "Una nota guardada debe seguir ahí al recargar.",
            ("Sin verificación", "Con verificación"),
            '<label class="fault"><input type="checkbox" checked> Introducir un fallo al guardar</label>',
        ),
    }
    title, goal, modes, control = specs[name]
    svg = (ART / f"demo-{name}.svg").read_text(encoding="utf-8")
    return f"""<div class="sim" data-demo="{name}" role="group" aria-label="{escape(title)}">
      <div class="question"><strong>{title}</strong><p>{goal}</p></div>
      <div class="sim-options">
        <button type="button" aria-pressed="true">{modes[0]}</button>
        <button type="button" aria-pressed="false">{modes[1]}</button>
      </div>
      <div class="scene">{svg}</div>
      <div class="experiment">{control}</div>
      <div class="explanation" aria-live="polite" aria-atomic="true">
        <div class="phase"><span></span><strong></strong></div>
        <p></p>
      </div>
      <div class="walk">
        <button type="button" class="restart" aria-label="Reiniciar" title="Reiniciar">
          <svg viewBox="0 0 24 24"><path d="M4 5v6h6M4 11a8 8 0 1 1 1 6"/></svg>
        </button>
        <button type="button" class="previous" aria-label="Paso anterior" title="Paso anterior">
          <svg viewBox="0 0 24 24"><path d="M4 12h16M11 5l-7 7 7 7"/></svg>
        </button>
        <button type="button" class="advance"></button>
      </div>
    </div>"""
