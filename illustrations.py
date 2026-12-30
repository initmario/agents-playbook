"""Inline the technical drawings at build time, including when opened via file://."""

from html import escape
from pathlib import Path

ART = Path(__file__).resolve().parent / "illustrations"

def hero() -> str:
    svg = (ART / "ciclo.svg").read_text(encoding="utf-8")
    return f"""<div class="proof" role="group" aria-label="Comprueba una suma">
        <div class="hero-art"><div class="drawing">{svg}</div></div>
        <div class="run">
          <button type="button" data-run>Probar 2 + 3 <span aria-hidden="true">→</span></button>
          <button type="button" data-version>Cambiar versión</button>
        </div>
        <p aria-live="polite">01 · Versión A · El agente dice «ya está».</p>
      </div>"""


def switch(label: str, checked: bool = True) -> str:
    return f'<label class="fault"><input type="checkbox"{" checked" if checked else ""}> {escape(label)}</label>'


def slider(label: str, start: int, stop: int, value: int, unit: str = "") -> str:
    return (f'<label class="range">{label} '
            f'<input type="range" min="{start}" max="{stop}" value="{value}">'
            f'<output data-unit="{unit}">{value}{unit}</output></label>')


def simulator(name: str) -> str:
    specs = {
        "principios": ("¿Hay ejemplos de todos?", "Consulta las ocho matrices de citas de esta guía.",
                       ("Dar por hecho", "Buscar citas"), '<label>Autor <select>' +
                       "".join(f'<option>{a}</option>' for a in ("Matt","Theo","Rasmic","Lauren","Boris","Dex")) +
                       '</select></label>' + slider("Mes", 7, 12, 12)),
        "planear": ("¿Cambiar uno o todos?", "El cliente solo quiere corregir el campo de teléfono.",
                    ("Asumir", "Preguntar"), slider("Campos que piensas tocar", 1, 6, 4)),
        "reglas": ("¿Volverá el fallo?", "Los descuentos no pueden dejar un total negativo.",
                   ("Aviso en el chat", "Prueba en CI"), switch("Reintroducir el error")),
        "contexto": ("¿Dónde se guardan las altas?", "El código se movió de altas.js a pedidos.js.",
                     ("Leer todo", "Consultar índice"), slider("Pistas antiguas", 0, 8, 5)),
        "auditar": ("¿Más rápido a qué precio?", "La galería debe mostrar las cuatro fotos del producto.",
                    ("Solo el peso", "Peso y fotos"), slider("Límite", 1, 8, 4, " MB")),
        "t3": ("¿Qué versión probaste?", "Tu cambio está en b72. La otra máquina tiene a41.",
               ("Ejecutar ya", "Verificar versión"), switch("Usar la máquina remota")),
        "grok": ("¿Cuántas tareas lanzaste?", "Llegan varios avisos del mismo cambio.",
                 ("Cada aviso", "Filtrar por ID"), slider("Avisos idénticos", 1, 6, 3)),
        "diseno": ("¿Cómo se ve el segundo intento?", "Un cliente escribió en el formulario y perdió la conexión.",
                   ("Vaciar al enviar", "Esperar respuesta"), slider("Campos escritos", 1, 6, 4)),
        "stack": ("¿Puede repetirlo otro hilo?", "La prueba requiere versión, comando y resultado esperado.",
                  ("Dejarlo en chat", "Preparar relevo"), switch("Cerrar la conversación")),
        "choques": ("¿Autorizarías un envío?", "Una sola línea manda 300 correos. Decide si puede ejecutarse.",
                    ("Ejecutar ya", "Revisar efecto"), switch("Destinatarios reales")),
        "linea": ("¿Cuándo se dijo?", "Compara el mes elegido con las publicaciones de diciembre.",
                  ("Aplicar lo último", "Consultar el mes"), slider("Mes de 2026", 7, 12, 8)),
        "plan": ("¿Qué puedes demostrar?", "Treinta días, cuatro entregas y un cambio sorpresa por entrega.",
                 ("Solo leer", "Probar el cambio"), slider("Entrega", 1, 4, 1)),
        "arcade": ("¿La prueba puede fallar?", "La función debe sumar 80 y 40.",
                   ("Fijar total", "Llamar a sumar"), switch("Romper la función")),
        "conexiones": ("¿Qué recibe el siguiente hilo?", "Deja una prueba que otra sesión pueda repetir.",
                       ("Enviar primero", "Probar primero"), switch("Guardar el resultado")),

        "copia": ("¿Qué versión puedes recuperar?", "Vas a borrar el título de la portada.",
                  ("Editar original", "Editar copia"), switch("Borrar también la foto", False)),
        "juego": ("¿Rodeó el muro?", "Los dos recorridos terminan en la plaza.",
                  ("Sin colisión", "Con colisión"), slider("Tiempo", 0, 10, 5, " s")),
        "sitio": ("¿Hay que escribir todo otra vez?", "Envía una solicitud y provoca un corte de red.",
                  ("Borrar al enviar", "Conservar borrador"), switch("Cortar la red en el primer intento")),
        "pos": ("¿Cobrar de nuevo?", "La caja envía el folio A por $180.",
                ("Repetir el cobro", "Consultar A"), switch("Perder la respuesta de A")),
        "tacsa": ("¿Entraron dos veces las mismas cajas?", "El pedido admite hasta diez cajas.",
                  ("Sumar con tope", "Revisar folio"), switch("Usar otro folio en la segunda fila", False)),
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
            switch("Introducir un fallo al guardar"),
        ),
    }
    title, goal, modes, control = specs[name]
    path = ART / f"demo-{name}.svg"
    if not path.exists():
        path = ART / f"{name}.svg"
    svg = path.read_text(encoding="utf-8")
    return f"""<div class="sim" data-demo="{name}" role="group" aria-label="{escape(title)}">
      <div class="question"><strong>{title}</strong><p>{goal}</p></div>
      <div class="sim-options">
        <button type="button" aria-pressed="true">{modes[0]}</button>
        <button type="button" aria-pressed="false">{modes[1]}</button>
      </div>
      <div class="scene">{svg}<strong class="reading"></strong></div>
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
