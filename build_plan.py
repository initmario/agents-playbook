#!/usr/bin/env python3
"""Build the plan and validate the cited message of each original."""
import html
import re

from sources import ROOT, source, sources_html, must_contain, messages
from challenges import DAYS, STAGES as EXERCISES, challenge, pieces
from illustrations import simulator
from workshop import PROJECTS, picker, journal, request, refs, illustration

PLAN = ROOT / "plan-30-dias"
STAGES = [
    (1, 7, "Reproduce un fallo", "Graba un recorrido del juego y deja instrucciones que funcionen desde cero.",
     "Cambia la velocidad del juego. ¿Tu prueba todavía detecta un cruce de pared?", "objetivo mutacion"),
    (8, 14, "Entrega el contexto", "Deja una decisión de diseño del sitio y una prueba que otro hilo pueda repetir.",
     "El cliente usa un nombre de 60 caracteres. ¿Puedes completar el formulario en el celular?", "relevo diseño"),
    (15, 21, "Protege una regla", "En el POS ficticio, demuestra que repetir una operación no duplica el cargo.",
     "La caja reinicia justo después de cobrar. ¿Qué prueba distingue un cargo de dos?", "propiedad probar"),
    (22, 30, "Delega con límites", "Ensaya con recepciones de TACSA. Deja un registro de duplicados y una forma de apagar el flujo.",
     "Otro folio trae la misma cantidad. ¿Lo conservas? Muestra el historial y ensaya volver atrás.", "cola puerta"),
]


def page(title, body):
    return f"""<!DOCTYPE html>
<html lang="es-MX">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <script src="theme.js"></script>
  <link rel="stylesheet" href="styles.css">
  <link rel="stylesheet" href="simulators.css">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
</head>
<body>
  <main class="wrap plan">
    <div class="theme-bar"><nav><a href="index.html">Volver a la guía</a> · <a href="plan.html">Plan de 30 días</a></nav><div class="theme-picker"></div></div>
    {body}
  </main>
  {pieces(body)}
  <script src="app.js"></script>
  <script src="challenges.js"></script>
  {'<script src="simulations/guide.js"></script><script src="simulators.js"></script>' if 'data-demo=' in body else ''}
</body>
</html>
"""


def examples(day):
    cases = {
        "juego": ("Dobla la esquina de la plaza", "Anota qué puede tapar la cámara", "Prueba el muro desde el otro lado", "Guarda y recupera la posición del jugador"),
        "sitio": ("Simula un envío fallido", "Conserva el nombre al reintentar", "Prueba una pantalla angosta", "Repite el envío sin crear dos solicitudes"),
        "pos": ("Simula el doble toque en Cobrar", "Define qué significa pendiente", "Reinicia antes de recibir la respuesta", "Compara el ticket con el registro de cargos"),
        "tacsa": ("Registra dos veces el folio R1", "Aclara cuándo una caja queda disponible", "Cambia la cantidad del mismo folio", "Repite un lote con dos entregas distintas de cuatro cajas"),
    }
    stage = min((day - 1) // 7, 3)
    return "".join(f'<p class="note" data-mission="{key}"><strong>{PROJECTS[key]}</strong> · {cases[key][stage]}.</p>'
                   for key in PROJECTS)


def read_day(path):
    text = path.read_text(encoding="utf-8")
    intro, *sections = text.split("\n## ")
    title, time, practice = intro.strip().split("\n\n")
    parts = dict(section.strip().split("\n\n", 1) for section in sections)
    cited = []
    for url, handle, file in re.findall(
        r"- Post: (\S+)\n- Archivo: `posts/([^/]+)/([\w-]+\.md)`", parts["Fuentes"]
    ):
        item = source(handle, file, url.split("/")[-1])
        if item["url"] != url:
            raise ValueError(f"{path}: {url}")
        cited.append(item)
    originals = []
    for quote in re.findall(r"```text\n(.*?)\n```", parts["Originales de referencia"], re.S):
        match = next((i for i in cited if quote in messages(i["file"])[i["url"]][1]), None)
        if not match:
            raise ValueError(f"{path}: cita fuera de su mensaje {quote[:60]}")
        must_contain(match, quote)
        escaped = html.escape(quote).replace(" \n", "&#32;\n")
        originals.append(f'<pre data-source="{match["status"]}">{escaped}</pre>')
    if not originals:
        raise ValueError(f"{path}: faltan citas")
    seed, marker = parts["Nota opcional para X"].split("\n\n<!-- ilustracion: ")
    prompt = parts["Pedido para el chat"]
    if path.stem not in ("dia-19", "dia-29") and not prompt.startswith("Solo lectura."):
        raise ValueError(f"{path}: revisa el alcance")
    body = f'''<!-- ilustracion: {marker}
    <h1>{html.escape(title[2:])}</h1>
    <div class="switcher">{picker()}<span>{html.escape(time)}</span></div>
    {examples(int(path.stem[-2:]))}
    <p>{html.escape(practice)}</p>
    {challenge(DAYS[int(path.stem[-2:]) - 1])}
    <h2>Pedido para el chat</h2>
    <p class="note">Primero comparte el caso de tu proyecto en una copia local. Omite secretos y datos de clientes.</p>
    {request(prompt)}
    <h2>Cómo sabes que funcionó</h2>
    <p>{html.escape(parts["Cómo sabes que funcionó"])}</p>
    <details class="original"><summary>Ver originales · pueden pedir más permisos</summary>
    {''.join(originals)}</details>
    {sources_html(cited)}
    {journal(path.stem)}
    <details><summary>Nota opcional para X</summary><p>{html.escape(seed)}</p></details>'''
    return title[2:], body


def main():
    days = {}
    for n in range(1, 31):
        key = f"dia-{n:02}"
        title, body = read_day(PLAN / f"{key}.md")
        days[n] = title
        prev = f'<a href="dia-{n-1:02}.html">← Día {n-1}</a>' if n > 1 else '<a href="index.html#empieza">← Mi reto</a>'
        nxt = f'<a href="dia-{n+1:02}.html">Día {n+1} →</a>' if n < 30 else '<a href="plan.html">Ver mis entregas →</a>'
        for first, last, name, goal, surprise, keys in STAGES:
            if last == n:
                body += f'<details class="card"><summary>Reto sorpresa · {name}</summary><p>{goal} {surprise}</p>{challenge(EXERCISES[last])}{refs(keys)}</details>'
        body += f'<nav class="switcher">{prev}{n} de 30{nxt}</nav>'
        (ROOT / f"{key}.html").write_text(page(title, body), encoding="utf-8")

    body = f'''<!-- ilustracion: Una entrega exige evidencia. Sin ella solo avanza el calendario, con ella pasa la prueba. Interacción sugerida, intenta cerrar una etapa y revela el caso sorpresa. -->
    <h1>Plan de 30 días</h1>
    <p>Cuatro entregas (interpretación). Usa los ejemplos o adapta los 30 días a un solo proyecto. Los días 7, 14, 21 y 28 son repasos de 20 a 30 minutos. Reserva de 30 a 45 para los demás.</p>
    <div class="switcher">{picker()} <a data-resume href="dia-01.html">Comenzar el día 1</a></div>
    <p data-count hidden></p>
    {simulator("plan")}
    <details data-backup hidden><summary>Respaldar mi bitácora</summary>
    <p>Los datos se quedan en este navegador. El respaldo incluye todos tus proyectos. Importarlo reemplaza el avance actual.</p>
    <button data-export>Descargar JSON</button>
    <label>Importar JSON <input type="file" accept=".json" data-import></label>
    <button data-clear>Borrar avance</button><p role="status"></p></details>'''
    for first, last, name, goal, surprise, keys in STAGES:
        rows = "".join(f'<li><a href="dia-{n:02}.html">{html.escape(days[n])}</a> <span data-day="dia-{n:02}"></span></li>'
                       for n in range(first, last + 1))
        body += f'''<article class="card">
        {illustration(name, "solo se marcan días. Con ella, demuestras la entrega", "revela un caso sorpresa y vuelve a correr la prueba")}
        <h2>{name}</h2><p>{goal}</p><ul class="days">{rows}</ul>
        <details><summary>Reto sorpresa</summary><p>{surprise}</p>{challenge(EXERCISES[last])}</details>{refs(keys)}</article>'''
    (ROOT / "plan.html").write_text(page("Plan de 30 días", body), encoding="utf-8")
    print("Plan y 30 días verificados")


if __name__ == "__main__":
    main()
