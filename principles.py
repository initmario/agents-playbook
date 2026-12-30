"""Underlying Principles section for the Spanish guide.

Every English quote is checked against the saved post file before the page is written.
"""

from __future__ import annotations

import html

AUTHORS = [
    ("mattpocockuk", "Matt"),
    ("theo", "Theo"),
    ("Rasmic", "Rasmic"),
    ("poteto", "Lauren"),
    ("bcherny", "Boris"),
    ("dexhorthy", "Dex"),
]
MONTHS = [
    ("2026-07", "jul"),
    ("2026-08", "ago"),
    ("2026-09", "sep"),
    ("2026-10", "oct"),
    ("2026-11", "nov"),
    ("2026-12", "dic"),
]


def source(handle: str, filename: str, status: str) -> dict:
    return {
        "handle": handle,
        "file": f"posts/{handle}/{filename}",
        "url": f"https://x.com/{handle}/status/{status}",
        "month": filename[:7],
    }


# Quotes below were copied from the saved .md files. build_site.must_contain checks them again.
PRINCIPLES = [
    {
        "id": "ciclo",
        "name": "Cerrar el ciclo",
        "statement": "El agente tiene que poder comprobar su propio trabajo; si no puede, tú sigues siendo el cuello de botella.",
        "why": "Un modelo más capaz escribe más rápido y también se equivoca más rápido. La comprobación sigue haciendo falta porque el resultado se juzga por lo que el programa hace, no por lo bien que el modelo habla.",
        "apply": "Esta semana, en el juego 3D de Tapachula, corre <code>/create-verification-skill</code> en pstack y no aceptes un cambio hasta ver un video o una captura del flujo de entrar a la plaza.",
        "links": [
            ("Verificar el trabajo", "#verificar"),
            ("Día 2", "dia-02.html"),
            ("Día 3", "dia-03.html"),
            ("Día 4", "dia-04.html"),
            ("Día 15", "dia-15.html"),
        ],
        "backing": {
            "mattpocockuk": ["2026-07", "2026-09", "2026-11"],
            "theo": ["2026-09", "2026-10", "2026-12"],
            "Rasmic": ["2026-11", "2026-12"],
            "poteto": ["2026-07", "2026-08", "2026-09", "2026-10", "2026-11", "2026-12"],
            "bcherny": ["2026-08", "2026-09", "2026-12"],
            "dexhorthy": ["2026-07", "2026-11", "2026-12"],
        },
        "evidence": [
            (
                source("dexhorthy", "2026-07-29-2082615161819717857.md", "2082615161819717857"),
                "“back pressure” (tests, verification, performance testing) that drives model inside a particular task/goal",
            ),
            (
                source("poteto", "2026-07-30-2082874054483255805.md", "2082874054483255805"),
                "/create-verification-skill creates a skill that teaches your agent how to run, control, and debug your app.",
            ),
            (
                source("theo", "2026-09-08-2097242500377522319.md", "2097242500377522319"),
                "Give it what it needs to verify its work.",
            ),
            (
                source("mattpocockuk", "2026-11-05-2118313863917564136.md", "2118313863917564136"),
                "How do we make this change fully verifiable?",
            ),
            (
                source("Rasmic", "2026-12-02-2128351848272728276.md", "2128351848272728276"),
                "You need a good verifier that your agent can loop work against",
            ),
            (
                source("bcherny", "2026-12-23-2135821781680509089.md", "2135821789733499201"),
                "This might be the one tip that is still as relevant today as it was a year ago.",
            ),
        ],
    },
    {
        "id": "entorno",
        "name": "El código es el entorno",
        "statement": "El código, los tipos y los lints deciden qué errores puede cometer el agente; una instrucción en prosa no lo decide.",
        "why": "Los modelos copian lo que ya existe y toman el camino corto. Eso no cambia cuando el modelo mejora: si el mal patrón sigue siendo fácil de escribir, el siguiente agente lo vuelve a escribir.",
        "apply": "Esta semana, en un sitio de cliente, toma una corrección que ya le hiciste dos veces al agente y conviértela en un lint, un tipo o un cambio de API, en lugar de repetir la instrucción en el chat.",
        "links": [
            ("Convertir correcciones en reglas", "#reglas"),
            ("Día 5", "dia-05.html"),
            ("Día 20", "dia-20.html"),
        ],
        "backing": {
            "mattpocockuk": ["2026-08", "2026-10", "2026-11"],
            "theo": ["2026-07", "2026-11", "2026-12"],
            "poteto": ["2026-07", "2026-08", "2026-10", "2026-12"],
            "bcherny": ["2026-09", "2026-12"],
            "dexhorthy": ["2026-09", "2026-12"],
        },
        "evidence": [
            (
                source("theo", "2026-07-30-2082792644737208446.md", "2082792644737208446"),
                "If you architect your codebase correctly and can map changes in your head, it's pretty easy to know where to cut and split your work up accordingly",
            ),
            (
                source("mattpocockuk", "2026-08-17-2089336734530109837.md", "2089336734530109837"),
                "If your code sucks, your agent will too.",
            ),
            (
                source("poteto", "2026-08-16-2089067865098113024.md", "2089166694719922483"),
                "your codebase is a form of memory too",
            ),
            (
                source("bcherny", "2026-09-01-2095006371976753273.md", "2095006371976753273"),
                "We have a ton of custom lint rules in the Claude and Claude Code codebase. It’s a great way to reliably enforce guardrails.",
            ),
            (
                source("dexhorthy", "2026-09-15-2099909107297722614.md", "2099909107297722614"),
                "The same guardrails and bumper lanes we’re been building into systems for decades to enable new hires, contractors, are even more important now that agents are writing the majority of code",
            ),
            (
                source("theo", "2026-12-06-2129504520174776748.md", "2129504520174776748"),
                "If they can't, your code sucks and should be fixed.",
            ),
        ],
    },
    {
        "id": "prosa",
        "name": "La prosa se queda vieja",
        "statement": "Una spec, un comentario o una skill que solo repite el código se desincroniza; lo que se puede comprobar con un test o un lint no debe vivir solo en texto.",
        "why": "El código cambia y el texto no se actualiza solo. Un modelo más listo lee el texto viejo con más confianza, y por eso el texto suelto sigue siendo un riesgo.",
        "apply": "Esta semana, abre el AGENTS.md del juego o de un cliente y borra cada frase que el código, un tipo o un test ya dicen. Deja solo lo que un check no puede decidir.",
        "links": [
            ("AGENTS.md, contexto y navegación", "#contexto"),
            ("Día 11", "dia-11.html"),
            ("Día 20", "dia-20.html"),
        ],
        "backing": {
            "mattpocockuk": ["2026-08", "2026-10", "2026-11"],
            "poteto": ["2026-08", "2026-10", "2026-12"],
            "bcherny": ["2026-12"],
            "dexhorthy": ["2026-08", "2026-10", "2026-11"],
        },
        "evidence": [
            (
                source("mattpocockuk", "2026-08-01-2083563195671667176.md", "2083563195671667176"),
                "As soon as a new commit arrives, the cache will likely go stale",
            ),
            (
                source("poteto", "2026-10-13-2110214054950408610.md", "2110214054950408610"),
                "comments go stale very quickly and confuse agents and people",
            ),
            (
                source("dexhorthy", "2026-10-25-2114408588991222156.md", "2114408588991222156"),
                "PLEASE stop putting stuff that’s in the weights in your skills.",
            ),
            (
                source("dexhorthy", "2026-11-20-2123816567259697401.md", "2123816567259697401"),
                "storing two copies of truth is likely to slow down agents and humans",
            ),
            (
                source("poteto", "2026-12-03-2128593148456898836.md", "2128593148456898836"),
                "increasingly feel like most if not all of the unstructured text you have in your codebase is a liability",
            ),
            (
                source("bcherny", "2026-12-23-2135821781680509089.md", "2135852965693190250"),
                "Start by deleting your CLAUDE.md’s and other scaffolding, and turning off graph MCPs.",
            ),
        ],
    },
    {
        "id": "alinear",
        "name": "Alinear antes de construir",
        "statement": "El modelo no adivina lo que no dijiste: hay que dejar el problema claro y comprobar que lo entendió antes de que escriba código.",
        "why": "Matt lo dice en octubre: los modelos serán más listos y la distancia de comunicación se queda igual. Un modelo mejor ejecuta con más fidelidad lo que entendió, incluido lo que entendió mal.",
        "apply": "Antes del siguiente cambio del juego, en T3 Code o con Grok Bot, pide que repita el problema y el objetivo con sus palabras. Corrige ese resumen antes de dejarlo programar.",
        "links": [
            ("Definir el problema y planear", "#planear"),
            ("Día 1", "dia-01.html"),
            ("Día 8", "dia-08.html"),
        ],
        "backing": {
            "mattpocockuk": ["2026-08", "2026-10"],
            "theo": ["2026-08", "2026-10"],
            "poteto": ["2026-09", "2026-10", "2026-11"],
            "bcherny": ["2026-10", "2026-12"],
            "dexhorthy": ["2026-11"],
        },
        "evidence": [
            (
                source("mattpocockuk", "2026-08-01-2083563195671667176.md", "2083563195671667176"),
                "However good a model is, it's always going to have a communication barrier.",
            ),
            (
                source("theo", "2026-08-13-2088057260807532867.md", "2088057260807532867"),
                "Gotta say that Matt's \"grill-me\" skill is exceptional and helps a ton with getting agents aligned with my brain",
            ),
            (
                source("poteto", "2026-09-28-2104744961904394699.md", "2104745542828122358"),
                "just yap for 10 minutes over voice and then ask it to restate the problem and your goals",
            ),
            (
                source("mattpocockuk", "2026-10-12-2109669535250776362.md", "2109669535250776362"),
                "The communication gap will stay the same size",
            ),
            (
                source("bcherny", "2026-10-06-2107565388250874193.md", "2107565388250874193"),
                "1. What you want it to do",
            ),
            (
                source("dexhorthy", "2026-11-17-2122805408230429095.md", "2122805408230429095"),
                "/grill-me is popular because it extracts intent from human to agent",
            ),
        ],
    },
    {
        "id": "juicio",
        "name": "El humano se queda con el juicio",
        "statement": "Un modelo más capaz escribe más código; decidir qué construir, qué está bien y qué no se puede delegar del todo.",
        "why": "La parte táctica se abarata. La decisión de qué vale la pena, y la barra de calidad, siguen siendo de quien responde por el producto. Un modelo mejor no elige tus prioridades.",
        "apply": "Esta semana, escribe en una nota corta el objetivo del juego y la barra de un sitio de cliente. Deja la implementación al agente y revisa tú cualquier decisión difícil de deshacer.",
        "links": [
            ("Empieza aquí", "#empieza"),
            ("Día 18", "dia-18.html"),
            ("Día 29", "dia-29.html"),
        ],
        "backing": {
            "mattpocockuk": ["2026-08", "2026-09", "2026-10", "2026-11"],
            "theo": ["2026-09", "2026-12"],
            "Rasmic": ["2026-10"],
            "poteto": ["2026-08", "2026-09", "2026-10"],
            "bcherny": ["2026-09", "2026-12"],
            "dexhorthy": ["2026-08", "2026-09", "2026-10", "2026-11", "2026-12"],
        },
        "evidence": [
            (
                source("mattpocockuk", "2026-08-23-2091434155561107647.md", "2091434155561107647"),
                "I agree that AI has largely eaten tactical programming. But I've seen no evidence that it can think strategically.",
            ),
            (
                source("poteto", "2026-08-22-2091229896907595821.md", "2091229896907595821"),
                "you still want humans thoughtfully and intentionally steering this outcome.",
            ),
            (
                source("dexhorthy", "2026-09-02-2095203711832248569.md", "2095203711832248569"),
                "Smarter models is upgrades which just makes your half assed approach incrementally more effective but doesn’t fix the foundation",
            ),
            (
                source("bcherny", "2026-09-10-2098217571153838124.md", "2098217573276131577"),
                "Your job is to hold the bar on code quality.",
            ),
            (
                source("Rasmic", "2026-10-22-2113285922703728772.md", "2113285922703728772"),
                "you still need engineers (more than ever now)",
            ),
            (
                source("dexhorthy", "2026-12-06-2129689840921006381.md", "2129689840921006381"),
                "you should maintain system understanding",
            ),
        ],
    },
    {
        "id": "palabra",
        "name": "No creer el «ya está»",
        "statement": "Que el modelo diga que terminó, o que explique por qué algo funciona, no prueba que el cambio esté bien.",
        "why": "Los modelos siguen afirmando con seguridad. En diciembre Rasmic ve a un modelo saltarse pasos, y Theo vuelve a pedir que se lea el código. La explicación del modelo no es la prueba.",
        "apply": "Cuando un agente de T3 Code diga que el cambio del juego ya funciona, no lo aceptes. Abre la preview, juega el flujo y mira el diff o la captura.",
        "links": [
            ("Verificar el trabajo", "#verificar"),
            ("Día 15", "dia-15.html"),
            ("Día 16", "dia-16.html"),
        ],
        "backing": {
            "theo": ["2026-08", "2026-11", "2026-12"],
            "Rasmic": ["2026-12"],
            "poteto": ["2026-09", "2026-12"],
            "dexhorthy": ["2026-08", "2026-09", "2026-11", "2026-12"],
        },
        "evidence": [
            (
                source("theo", "2026-08-29-2093855759532765397.md", "2093855759532765397"),
                "Opus 5 seems good until you ship the code",
            ),
            (
                source("dexhorthy", "2026-08-25-2092287401901363518.md", "2092287401901363518"),
                "You can’t claim “the models are good enough that I don’t have to read the code”.",
            ),
            (
                source("poteto", "2026-09-09-2097732320606507506.md", "2097732320606507506"),
                "they still often state things confidently without backing it up with data or actually reading the code needed to build up a mental model of how it works.",
            ),
            (
                source("theo", "2026-11-08-2119606132775997905.md", "2119606132775997905"),
                "do not trust ANYTHING your agents say about MCP",
            ),
            (
                source("Rasmic", "2026-12-18-2134024527793254542.md", "2134024527793254542"),
                "will straight up skip steps and not do things its been told to do",
            ),
            (
                source("theo", "2026-12-23-2135899342976512427.md", "2135899342976512427"),
                "Read code (yes really)",
            ),
        ],
    },
    {
        "id": "check",
        "name": "El fallo repetido se vuelve un check",
        "statement": "Si corriges el mismo error dos veces, el arreglo duradero es un lint, un test o un cambio de código, no otra conversación.",
        "why": "Cada generación de modelos vuelve a cometer los errores que el entorno todavía permite. Convertir el fallo en un check hace que el siguiente modelo, y el siguiente mes, no dependan de que alguien se acuerde.",
        "apply": "Elige un bug del juego o de un cliente que ya hayas corregido más de una vez. Esta semana pide un test o un lint que falle si ese bug vuelve.",
        "links": [
            ("Convertir correcciones en reglas", "#reglas"),
            ("Día 5", "dia-05.html"),
            ("Día 19", "dia-19.html"),
            ("Día 21", "dia-21.html"),
        ],
        "backing": {
            "mattpocockuk": ["2026-09", "2026-10", "2026-11"],
            "theo": ["2026-08", "2026-10"],
            "poteto": ["2026-08", "2026-10", "2026-11"],
            "bcherny": ["2026-12"],
            "dexhorthy": ["2026-09", "2026-12"],
        },
        "evidence": [
            (
                source("theo", "2026-08-11-2087327258705014930.md", "2087327258705014930"),
                "point agents at the diffs and ask “why didn’t we do it this way?”",
            ),
            (
                source("poteto", "2026-08-20-2090546476464451907.md", "2090546476464451907"),
                "every weed you pull becomes a rule, so it can't grow back.",
            ),
            (
                source("mattpocockuk", "2026-09-15-2099859946053533933.md", "2099859946053533933"),
                "Found an error? Do a /retro, and make it impossible next time",
            ),
            (
                source("theo", "2026-10-28-2115611204001661029.md", "2115611204001661029"),
                "You can prevent the slop, you just have to care enough to do it.",
            ),
            (
                source("poteto", "2026-11-01-2117004709198475365.md", "2117043478140276847"),
                "every time i found an issue in the code i asked bot to make a lint rule against it",
            ),
            (
                source("bcherny", "2026-12-25-2136639215517786301.md", "2136639215517786301"),
                "Look at every past bug and regression, and implement the ci checks that would have prevented them.",
            ),
        ],
    },
    {
        "id": "plan",
        "name": "Planear lo justo",
        "statement": "Planear de más y planear de menos cuestan; el plan útil baja el riesgo del cambio y luego se comprueba contra algo que se puede ver.",
        "why": "Los modelos de diciembre siguen necesitando el problema bien acotado, y un plan largo sigue pudiendo ser teatro. La fidelidad correcta depende del tamaño del cambio, no del modelo de la semana.",
        "apply": "Para el siguiente cambio de un sitio de cliente, dedica unos 30 minutos a decir qué tiene que quedar cierto al final. Si el cambio es grande, pide un prototipo visible antes de un plan largo.",
        "links": [
            ("Definir el problema y planear", "#planear"),
            ("Día 6", "dia-06.html"),
            ("Día 9", "dia-09.html"),
        ],
        "backing": {
            "mattpocockuk": ["2026-07", "2026-10", "2026-11"],
            "poteto": ["2026-08", "2026-09", "2026-12"],
            "bcherny": ["2026-10", "2026-12"],
            "dexhorthy": ["2026-07", "2026-08", "2026-12"],
        },
        "evidence": [
            (
                source("mattpocockuk", "2026-07-29-2082456028717654525.md", "2082456028717654525"),
                "We can think of waterfall as just 'planning at the wrong fidelity'",
            ),
            (
                source("dexhorthy", "2026-08-28-2093461423578059176.md", "2093461423578059176"),
                "do the right amount of planning to reduce expected pain",
            ),
            (
                source("poteto", "2026-09-09-2097732320606507506.md", "2097732320606507506"),
                "Don't overcook your plans when they're still abstract: let the agent answer open questions on its own through prototyping and verifying its own work.",
            ),
            (
                source("bcherny", "2026-10-06-2107565388250874193.md", "2107565388250874193"),
                "There's no need to be overly scaffolded or prescriptive for most tasks -- give Claude a goal, and it will figure it out.",
            ),
            (
                source("dexhorthy", "2026-12-06-2129689840921006381.md", "2129689840921006381"),
                "3) plan before you build - 30 minutes up front saves hours during review",
            ),
            (
                source("poteto", "2026-12-13-2132243920314872156.md", "2132243920314872156"),
                "i like not having a spec and keeping it fluid and iterative.",
            ),
        ],
    },
]

DISCARDED = [
    (
        "Revisión cruzada entre modelos",
        "Theo, Boris y Matt la usan, y en diciembre Theo todavía pide una segunda opinión. Lauren, en noviembre, dice que las revisiones adversariales son casi un desperdicio de tokens frente a la verificación empírica. No es estable entre autores.",
    ),
    (
        "No hace falta leer el código",
        "Theo y Lauren lo dicen en contextos concretos. Matt y Dex insisten en leer o en mantener la comprensión del sistema. El propio Theo, en diciembre, escribe “Read code (yes really)”.",
    ),
    (
        "La mantenibilidad ya no importa",
        "Lauren lo argumenta en octubre. Dex define el slop como código difícil de cambiar, y en diciembre dice que los modelos no mantienen solos un código con el tiempo.",
    ),
    (
        "Montar una software factory",
        "El término cambia de significado entre autores y meses. Lauren y Dex terminan pidiendo hablar de técnicas concretas. Lo que sí se sostiene es la verificación, los checks y el juicio humano.",
    ),
    (
        "El ranking de modelos de la semana",
        "Los seis publican comparaciones que se contradicen de un mes a otro. No es un principio.",
    ),
    (
        "Una skill o un producto concreto",
        "grill-me, pstack, T3 Code, Grok Bot, HumanLayer y Claude Code son medios. El principio es lo que esas herramientas intentan conseguir.",
    ),
    (
        "Lenguaje ubicuo de dominio",
        "Matt lo sostiene de julio a noviembre. En los otros cinco casi no aparece como práctica propia. No cruza autores.",
    ),
]


def _links(items: list[tuple[str, str]]) -> str:
    parts = []
    for label, href in items:
        parts.append(f'<a href="{html.escape(href)}">{html.escape(label)}</a>')
    return '<p class="related">En la guía: ' + " · ".join(parts) + "</p>"


def _strip(backing: dict[str, list[str]]) -> str:
    head = "".join(f"<th scope=\"col\">{html.escape(label)}</th>" for _, label in MONTHS)
    rows = []
    for handle, label in AUTHORS:
        months = set(backing.get(handle, []))
        cells = []
        for month, month_label in MONTHS:
            on = month in months
            mark = "sí" if on else "·"
            cls = "on" if on else "off"
            cells.append(
                f'<td class="{cls}"><span class="sr">{html.escape(label)} {html.escape(month_label)}: {"sí" if on else "no"}</span>'
                f'<span aria-hidden="true">{mark}</span></td>'
            )
        rows.append(f'<tr><th scope="row">{html.escape(label)}</th>{"".join(cells)}</tr>')
    return (
        '<div class="matrix"><table>'
        "<caption>Autores y meses con evidencia de este principio</caption>"
        f"<thead><tr><th scope=\"col\">Autor</th>{head}</tr></thead>"
        f"<tbody>{''.join(rows)}</tbody></table></div>"
    )


def _evidence(items: list[tuple[dict, str]], must_contain) -> str:
    blocks = []
    for src, quote in items:
        must_contain(src, quote)
        blocks.append(
            '<figure class="quote">'
            f"<blockquote>{html.escape(quote)}</blockquote>"
            f'<figcaption><a href="{html.escape(src["url"])}" target="_blank" rel="noopener noreferrer">Post en X · @{html.escape(src["handle"])}</a> '
            f'<a href="leer.html?f={html.escape(src["file"])}">Archivo .md</a></figcaption>'
            "</figure>"
        )
    return '<div class="evidence">' + "".join(blocks) + "</div>"


def section_html(must_contain) -> str:
    cards = []
    for index, principle in enumerate(PRINCIPLES, start=1):
        authors = sorted({src["handle"] for src, _ in principle["evidence"]})
        months = sorted({src["month"] for src, _ in principle["evidence"]})
        if len(principle["evidence"]) < 3 or len(authors) < 2 or len(months) < 2:
            raise SystemExit(f"principle {principle['name']} lacks cross-author evidence")
        cards.append(
            f'<article class="card principle" id="principio-{html.escape(principle["id"])}">'
            f'<h3><span class="num">{index}</span>{html.escape(principle["name"])}</h3>'
            f'<p class="statement">{html.escape(principle["statement"])}</p>'
            f'<p><span class="interp">(interpretación)</span> {html.escape(principle["why"])}</p>'
            f'{_strip(principle["backing"])}'
            f'{_evidence(principle["evidence"], must_contain)}'
            f'<p class="apply"><strong>Esta semana:</strong> {principle["apply"]}</p>'
            f'{_links(principle["links"])}'
            "</article>"
        )
    discarded = "".join(
        f"<li><strong>{html.escape(name)}.</strong> {html.escape(reason)}</li>"
        for name, reason in DISCARDED
    )
    lead = (
        "Principios que se sostienen aunque cambie el autor o el mes, y aunque los modelos mejoren. "
        "No son trucos de una herramienta. Cada cita se copió del archivo guardado. "
        '<span class="interp">(interpretación)</span> El orden sigue la fuerza de la evidencia: varios autores, y meses tempranos y tardíos.'
    )
    return (
        '<section id="principios">'
        "<h2>Underlying Principles</h2>"
        f'<p class="section-lead">{lead}</p>'
        + "".join(cards)
        + '<article class="card"><h3>Candidatos fuertes que no se quedaron</h3>'
        '<p><span class="interp">(interpretación)</span> Estos aparecieron con fuerza en la lectura, y se descartaron porque no cruzan autores o no se sostienen de julio a diciembre.</p>'
        f'<ul class="checks">{discarded}</ul></article>'
        "</section>"
    )
