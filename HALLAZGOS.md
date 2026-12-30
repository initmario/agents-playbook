# Hallazgos prácticos: construir software con agentes

Material para armar la página práctica. Los bloques de código son copias literales del texto publicado en X, salvo cuando se indique que se transcribieron de una imagen. Las recomendaciones propias están marcadas como **(interpretación)**.

## Empieza aquí

Orden sugerido, de mayor a menor impacto **(interpretación)**.

1. **Crea una skill de verificación para tu proyecto** — Fuente: [@poteto](https://x.com/poteto/status/2094457600259842065) · [archivo](posts/poteto/2026-08-31-2094457600259842065.md)
2. **Convierte tus instrucciones escritas en pruebas, tipos y lints** — Fuente: [@poteto](https://x.com/poteto/status/2128595523787431957) · [archivo](posts/poteto/2026-12-03-2128593148456898836.md)
3. **Corrige los errores repetidos de tu agente en este orden** — Fuente: [@poteto](https://x.com/poteto/status/2089067865098113024) · [archivo](posts/poteto/2026-08-16-2089067865098113024.md)
4. **Alinea al agente antes de que escriba código** — Fuente: [@poteto](https://x.com/poteto/status/2104744961904394699) · [archivo](posts/poteto/2026-09-28-2104744961904394699.md)
5. **Pide al agente que haga cada cambio verificable** — Fuente: [@mattpocockuk](https://x.com/mattpocockuk/status/2118313863917564136) · [archivo](posts/mattpocockuk/2026-11-05-2118313863917564136.md)
6. **Define los principios y objetivos de tu proyecto** — Fuente: [@poteto](https://x.com/poteto/status/2137630422595231887) · [archivo](posts/poteto/2026-12-28-2137630422595231887.md)
7. **Prueba varias opciones con prototipos** — Fuente: [@poteto](https://x.com/poteto/status/2097732320606507506) · [archivo](posts/poteto/2026-09-09-2097732320606507506.md)
8. **Configura tus bots de Grok Bot con un objetivo y un proceso** — Fuente: [@poteto](https://x.com/poteto/status/2123159537016533493) · [archivo](posts/poteto/2026-11-18-2123159537016533493.md)
9. **Limpia AGENTS.md y mejora la navegación del repo** — Fuente: [@mattpocockuk](https://x.com/mattpocockuk/status/2105951409887949107) · [archivo](posts/mattpocockuk/2026-10-02-2105951409887949107.md)
10. **Conecta T3 Code a una máquina Linux remota** — Fuente: [@theo](https://x.com/theo/status/2103710437951131865) · [archivo](posts/theo/2026-09-25-2103704797237096741.md)

## 1. Definir el problema y planear

### Haz que el agente repita el problema

Explica tu idea por voz durante unos 10 minutos y luego usa este prompt.

Fuente: [@poteto](https://x.com/poteto/status/2104744961904394699) · [archivo](posts/poteto/2026-09-28-2104744961904394699.md)

```text
restate in your own words what you think my goals are and what the problem i'm trying to solve is
```

### Antes de investigar un reporte

Fuente: [@poteto](https://x.com/poteto/status/2097732320606507506) · [archivo](posts/poteto/2026-09-09-2097732320606507506.md)

```text
/poteto-mode read this slack thread. restate in your own words and in plain english what you think the underlying issue is
```

```text
/teach me why you implemented it this way and not <other way>. what were the tradeoffs you made and why?
```

```text
/recall the work i did yesterday on virtualization and then read this bug report on slack
```

### Elige cuánto planear

Según el diagrama de la imagen:
1. Si el cambio es pequeño y puedes revisarlo rápido, pídelo directamente y revisa el diff.
2. Si no, empieza con /grill-with-docs para alinearte y definir el lenguaje del dominio.
3. Si durante esa conversación aparece mucha más incertidumbre, cambia a /wayfinder.

Fuente: [@mattpocockuk](https://x.com/mattpocockuk/status/2108216899439894574) · [archivo](posts/mattpocockuk/2026-10-08-2108216899439894574.md)

### Prepara un proyecto nuevo con tres skills

Fuente: [@poteto](https://x.com/poteto/status/2137630422595231887) · [archivo](posts/poteto/2026-12-28-2137630422595231887.md)

```text
- /design-principles: durable principles that you use to make decisions
- /project-goals: how do you measure success of the overall project and its subsystems?
- /empirical-research: research new asks and ideas against your principles and skills, empirically checked
```

Al principio, participa en las decisiones hasta completar los principios y objetivos; después evalúa esas skills.

### Planea un cambio grande

Lauren empieza recuperando contexto, escribe un tutorial de cómo se usaría la solución y luego le pide al agente que defienda el diseño.

Fuente: [@poteto](https://x.com/poteto/status/2097732320606507506) · [archivo](posts/poteto/2026-09-09-2097732320606507506.md)

```text
(1) /recall my work fixing virtualization bugs and perf issues from the past 7 days. use /how and /why to understand how our current virtualization implementation works.

(2) then use /poteto-mode planning and /technical-writing to come up with a new virtualization engine that categorically eliminates flickering and jittering. let's start by writing a tutorial on how i would use this new package to virtualize a React app

(3) after you write the plan, /teach me and prove to me why this new approach is superior to our current engine
```

### Prototipa antes de elegir

El asterisco después de /control-app es una nota de Lauren: representa la skill de verificación creada para tu app. Quítalo al usar el prompt.

Fuente: [@poteto](https://x.com/poteto/status/2097732320606507506) · [archivo](posts/poteto/2026-09-09-2097732320606507506.md)

```text
/poteto-mode prototype a few options for <feature request>. use /control-app* and take videos/screenshots for me to review and choose from
```

Para cambios arquitectónicos grandes, usa /architect. El flujo que describe Lauren:
1. Entender el sistema actual con /how y /why.
2. Generar varios diseños en paralelo.
3. Evaluarlos con otro modelo y combinar lo mejor.
4. Implementar sobre el diseño elegido.
5. Descartar y empezar de nuevo si el diseño estaba mal.

### Dale a Claude un objetivo, un esfuerzo y una forma de verificar

Boris recomienda hablarle a Claude como a un compañero de trabajo. Incluye:

Fuente: [@bcherny](https://x.com/bcherny/status/2107565388250874193) · [archivo](posts/bcherny/2026-10-06-2107565388250874193.md)

```text
1. What you want it to do
2. How much effort you want it to spend
3. How it should verify that it did the right thing
```

### Pide el resultado en lugar de detallar cada paso

Prompt que Boris pone como buen ejemplo:

Fuente: [@bcherny](https://x.com/bcherny/status/2135821793848156191) · [archivo](posts/bcherny/2026-12-23-2135821781680509089.md)

```text
fix the root causes for all our flakies. use the data from ci to find flakes. be exhaustive. do it weekly.
```

### Amplía el alcance de tus tareas

En vez de pedir que arregle una prueba, pide que arregle todas y evite que vuelvan a fallar. En vez de un bug, pide que vigile la cola de reportes y corrija y verifique cada uno. Conserva tu participación en las decisiones importantes de arquitectura.

Fuente: [@bcherny](https://x.com/bcherny/status/2135821804933611812) · [archivo](posts/bcherny/2026-12-23-2135821781680509089.md)

### Planea antes de construir, sin pasarte

Dex recomienda entender el sistema, planear alrededor de 30 minutos y dejar algunas decisiones para cuando estés en contacto con el código.

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2129689840921006381) · [archivo](posts/dexhorthy/2026-12-06-2129689840921006381.md)

```text
2) know your enemy - the data suggests models can't maintain a codebase over time, so you should maintain system understanding

with that in mind:

3) plan before you build - 30 minutes up front saves hours during review

4) don't over plan - specs etc are great but there are diminishing returns, and certain things can only be decided upon direct contact with the code / problem
```

### Instala una skill para investigar y planear

RPI es el flujo de investigación y planeación de HumanLayer. Dex también menciona revisar o reescribir skills y AGENTS.md con cada nueva generación de modelos.

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2127507969290195366) · [archivo](posts/dexhorthy/2026-11-30-2127507969290195366.md)

```text
npx skills add humanlayer/skills --skill rpi
```

### Combina preguntas al inicio con explicaciones visuales

Usa /grill-me para pasarle tu intención al agente y /show-me para entender lo que el agente propone o hizo.

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2122805408230429095) · [archivo](posts/dexhorthy/2026-11-17-2122805408230429095.md)

## 2. Verificar el trabajo de los agentes

### Crea y mantén una skill de verificación

1. Instala pstack y ejecuta /create-verification-skill.
2. Dale al agente herramientas para manejar tu app: en web puedes usar Chrome DevTools Protocol; en iOS, el simulador.
3. Crea una CLI pequeña para repetir esas acciones.
4. Prepara datos de prueba, usuarios de prueba y un entorno de desarrollo reproducible.
5. Usa un Feature Map: un mapa de las funciones de la app y cómo llegar a ellas desde la perspectiva del usuario.
6. Mantén todo actualizado con /maintain-verification-skill.

Lista de revisión para esa CLI:
- Comandos fáciles de combinar y subcomandos.
- Opción --dry-run en comandos destructivos.
- Errores que expliquen qué hacer después.
- Ayuda --help detallada.
- Salidas legibles por máquina, por ejemplo JSON.

Fuente: [@poteto](https://x.com/poteto/status/2094457600259842065) · [archivo](posts/poteto/2026-08-31-2094457600259842065.md)

```text
/create-verification-skill
```

```text
/maintain-verification-skill
```

### Antes de cerrar un cambio

Fuente: [@mattpocockuk](https://x.com/mattpocockuk/status/2118313863917564136) · [archivo](posts/mattpocockuk/2026-11-05-2118313863917564136.md)

```text
How do we make this change fully verifiable?
```

### Pide evidencia

Fuente: [@poteto](https://x.com/poteto/status/2127183911050690606) · [archivo](posts/poteto/2026-11-29-2127183911050690606.md)

```text
• be empirical
• prove empirically
```

### Ciclo de verificación y revisión

Fuente: [@Rasmic](https://x.com/Rasmic/status/2128351848272728276) · [archivo](posts/Rasmic/2026-12-02-2128351848272728276.md)

```text
1) preview links
2) agent tests feature out (should be recording)
3) agent gives pass or fail
4) if fail loop
5) if pass make pr and use @greptile for review
6) if 5/5 score ready to merge 
7) if not loop till 5/5
```

### Aísla, construye, demuestra y publica

Según el diagrama publicado por Rasmic:
1. Si la tarea es de solo lectura, no crees worktree ni PR.
2. Aísla el cambio: actualiza desde origin y crea un worktree y una rama desde origin/main.
3. Implementa siguiendo la arquitectura del proyecto.
4. Si cambió el comportamiento, guarda evidencia del fallo antes del arreglo y del éxito después (video, capturas, salidas).
5. Abre el PR con esa evidencia.
6. Repite la revisión automática hasta llegar a 5/5 sin hallazgos pendientes.
7. Haz merge solo si se te pidió.

Fuente: [@Rasmic](https://x.com/Rasmic/status/2125404841325293892) · [archivo](posts/Rasmic/2026-11-24-2125404841325293892.md)

### Verificación formal

Fuente: [@poteto](https://x.com/poteto/status/2119521036660314339) · [archivo](posts/poteto/2026-11-08-2119521036660314339.md)

```text
use /create-formal-verification-skill to model these state machines, one skill per subsystem. and use /statechart to visualize my most important user flows
```

TLA+ es un lenguaje para describir cómo cambia el estado de un sistema y encontrar errores en esa lógica.

### Crea skills de verificación por proyecto o subdirectorio

Dale al agente una forma de probar la app de punta a punta: un simulador, el navegador o un contenedor de Docker. Crea una skill llamada "verify" dentro de la carpeta .claude/skills/ correspondiente; puedes tener varias y anidarlas.

Fuente: [@bcherny](https://x.com/bcherny/status/2135821789733499201) · [archivo](posts/bcherny/2026-12-23-2135821781680509089.md)

### Haz que revise casos límite

Fuente: [@bcherny](https://x.com/bcherny/status/2135853371508814317) · [archivo](posts/bcherny/2026-12-23-2135821781680509089.md)

```text
use a workflow + my verify.md to check for edge cases
```

Fuente: [@bcherny](https://x.com/bcherny/status/2135848839303327922) · [archivo](posts/bcherny/2026-12-23-2135821781680509089.md)

```text
Try this: make sure you’re using medium/high effort, and if it’s still taking shortcuts, tell the model to figure out how to test fully e2e without shortcuts and document it succinctly in a verify.md skill for next time.
```

### Usa revisión automática y pruebas adversariales

Fuente: [@bcherny](https://x.com/bcherny/status/2087284684103537011) · [archivo](posts/bcherny/2026-08-11-2087284684103537011.md)

```text
use a dynamic workflow to adversarial test every edge case in an iOS simulator
```

```text
/code-review
```

### Busca errores con verificación formal

Boris usó Lean y también combina Lean con TLA+ para revisar flujos de datos, concurrencia y manejo de estado.

Fuente: [@bcherny](https://x.com/bcherny/status/2102543349102338309) · [archivo](posts/bcherny/2026-09-22-2102543349102338309.md)

Fuente: [@bcherny](https://x.com/bcherny/status/2102898067133595992) · [archivo](posts/bcherny/2026-09-22-2102543349102338309.md)

```text
1. Building a model of the program, targeting a tricky state machine or race-prone part of the code
2. Finding counter-examples in the model. These are suspected bugs
3. Reproducing the bugs
4. Fixing the bugs in the code
```

### Prueba propiedades del software, no solo casos exactos

Dex comparte una clase sobre probar propiedades del software en vez de su lógica exacta. Para probar más rápido, propone usar algoritmos deterministas que recorran el espacio de estados.

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2134725522223509833) · [archivo](posts/dexhorthy/2026-12-20-2134725522223509833.md)

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2133608171038216453) · [archivo](posts/dexhorthy/2026-12-17-2133608171038216453.md)

```text
If you're trying to enumerate every case, things will go a lot faster if you can use deterministic algorithms to test the whole state space!
```

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2130044688296214741) · [archivo](posts/dexhorthy/2026-12-07-2130044688296214741.md)

```text
6) help agents test their work (browsers, sims, local stacks, ios emulators, etc)
```

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2130044688296214741) · [archivo](posts/dexhorthy/2026-12-07-2130044688296214741.md)

```text
9) let models test their work with canaries, feature flags, and good metrics so they can continuously chase user value and biz outcomes
```

## 3. Convertir correcciones en reglas automáticas

### Cuando corrijas a tu agente

Busca eliminar la causa de la corrección, en este orden:

Fuente: [@poteto](https://x.com/poteto/status/2089067865098113024) · [archivo](posts/poteto/2026-08-16-2089067865098113024.md)

```text
in order of value:
1. categorically eliminate the problem through better architecture or choice of data structures
2. turn it into a lint rule or test so CI catches it
3. turn it into a skill or rule
4. have humans review the code to catch it (ngmi)
```

### Una instrucción corta para eso

Fuente: [@poteto](https://x.com/poteto/status/2134680206749352047) · [archivo](posts/poteto/2026-12-20-2134680206749352047.md)

```text
whenever you find yourself correcting your agent, tell it to "shift left"
```

### Limpia las instrucciones del repositorio

Fuente: [@poteto](https://x.com/poteto/status/2128595523787431957) · [archivo](posts/poteto/2026-12-03-2128593148456898836.md)

```text
Audit all unstructured agent-facing text in this repo (AGENTS.md, skills, cursor rules, architecture/spec markdown docs) and replace as much of it as possible with executable code, types, lints, and tests. Then prove empirically what text actually earns its context window.

1. Inventory: list every doc, rule, and skill file, its byte size, and classify each claim into:
   - Restates code or types (delete)
   - Mechanically enforceable (convert into a linter, compiler check, typed API, or test, then delete the prose)
   - Irreducible judgment call (candidate to keep, only if concise)

2. Prune and enforce: move enforceable rules into CI/lints/tests first, delete the dead prose, and shrink root instructions to only what automated checks cannot catch.

3. Run a blinded ablation eval before keeping any remaining instructions/skills:
   - Pick 1 to 2 representative real tasks from this repo with an objective rubric and stress tests.
   - Pre-register a prune rule before running (for example: drop the larger text set unless its median beats the smaller set by at least 2 points).
   - Run 3 fresh isolated replicates per condition on clean commits that differ ONLY in the text under test:
     - A: full current instructions/skills
     - B: domain-only instructions
     - C: minimal root instructions only (0 skills/extra docs)
   - Audit transcripts for leaks (verify which files were actually opened vs just sitting in the system prompt).
   - Grade blinded diffs + built artifacts only (strip branch names, SHAs, and notes) using a separate judge model + automated probe tests.

4. Report the scorecard, which docs/skills were never opened, where extra text hurt or helped, and delete everything that fails the pre-registered prune rule. Turn any recurring failure modes into tests or lints, not new prose.
```

### Aprovecha tus correcciones anteriores

Fuente: [@poteto](https://x.com/poteto/status/2111133080526495985) · [archivo](posts/poteto/2026-10-16-2111133080526495985.md)

```text
1. look through my slack/chat messages and code review comments where i've given feedback on PRs, code, architecture
2. use /recall on my past transcripts to learn how i steer agents
3. /poteto-mode use /correct and /architect on past commits to find the most common pitfalls agents fall into, then propose a plan to rearchitect the code i own so it's more agent friendly. answer open questions with prototyping rather than defer to me, and back the plan with real data. 
4. before you begin, use /sharpen + /in-your-own-words and confirm this prompt with me
```

### Limpia comentarios

Fuente: [@mattpocockuk](https://x.com/mattpocockuk/status/2123798388227403983) · [archivo](posts/mattpocockuk/2026-11-20-2123798388227403983.md)

```text
Take a look at every code comment in <my codebase | this section of the code>.

Categorise each comment as:

- Tautology: simply repeats what is already visible from the code
- Excuse: many comments allow the agent to get away with a hacky implementation, which then gets propagated through the code
- Stale: references code or implementation information that is no longer relevant
- Decision Record: documents an important, non-obvious decision about the code

For each comment, take this action:

- Tautology/Stale: delete the comment
- Excuse: delete the comment and file an issue to fix the hacky implementation
- Decision Record: move it into an ADR

Once this is done:

- Create a lint rule banning comments for <my codebase | this section of the code>
- Take a ratchet approach, assuming not all comments will be deleted this PR
- Create a /delete-comment skill in this repository so we can repeat this process later
- Estimate for me how many lines of code we'll shed by deleting all comments
```

### Convierte errores pasados en checks de CI

Fuente: [@bcherny](https://x.com/bcherny/status/2136639215517786301) · [archivo](posts/bcherny/2026-12-25-2136639215517786301.md)

```text
Look at every past bug and regression, and implement the ci checks that would have prevented them. Prefer simple checks like using types and lint rules where possible. Make sure your fixes are robust and won’t quickly regress as the codebase evolves. Hill climb until you find the guardrails that would have prevented 90% of past breakages.
```

### Usa herramientas deterministas para combatir el código de baja calidad

Dale a los agentes medidas para acercarse al resultado. Dex reserva el código sin revisar para prototipos, aprendizaje, proyectos personales y vistas previas.

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2130044688296214741) · [archivo](posts/dexhorthy/2026-12-07-2130044688296214741.md)

```text
7) fight slop with deterministic tools.
```

### Repite las reglas importantes o conviértelas en hooks

Si una regla importa durante todo el proceso, repítela en cada paso o usa un hook (una acción automática que ejecuta la herramienta).

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2114408588991222156) · [archivo](posts/dexhorthy/2026-10-25-2114408588991222156.md)

## 4. Configuración, AGENTS.md y contexto

### Simplifica AGENTS.md

Fuente: [@mattpocockuk](https://x.com/mattpocockuk/status/2107433940638457866) · [archivo](posts/mattpocockuk/2026-10-06-2107433940638457866.md)

```text
/writing-for-agents my AGENTS.md is a hot mess, propose a series of restructurings that:

- Remove no-ops
- Use progressive disclosure
- Move instructions to CODING_STANDARDS.md

Apply your work over three subagents, each more radical than the last. Create a single PR.
```

### Dónde poner cada instrucción

- Revisión automática: en una prueba o check.
- Indicación de dónde encontrar algo: en AGENTS.md.
- Regla de programación: en CODING_STANDARDS.md.

Fuente: [@mattpocockuk](https://x.com/mattpocockuk/status/2103108890787299645) · [archivo](posts/mattpocockuk/2026-09-24-2103038241578397823.md)

### Haz un repo central para varios proyectos

Crea un repositorio con tus skills, instrucciones y wiki. Arranca ahí al agente y apunta a los demás repos desde AGENTS.md.

Fuente: [@mattpocockuk](https://x.com/mattpocockuk/status/2120260969750540327) · [archivo](posts/mattpocockuk/2026-11-10-2120260969750540327.md)

```text
For skills, clone mattpocock/skills to ~/repos/skills.
For Sandcastle, clone mattpocock/sandcastle to ~/repos/sandcastle
```

### Limita el tamaño de los archivos

Fuente: [@mattpocockuk](https://x.com/mattpocockuk/status/2111708560715292675) · [archivo](posts/mattpocockuk/2026-10-18-2111708560715292675.md)

```text
Create a pre-commit hook that prevents files over 5,000 tokens. Tokens = bytes/4.

Run only on staged files. Ignore files which are not authored by agents, like lockfiles or codegen.

Provide explicit instructions on how to split files in the error message.
```

### Mejora la navegación del repo con /retro

Fuente: [@mattpocockuk](https://x.com/mattpocockuk/status/2105951409887949107) · [archivo](posts/mattpocockuk/2026-10-02-2105951409887949107.md)

```text
/retro read my last 10 coding agent sessions and find ways to make my repo easier to navigate. Find where agents take too long to find relevant information, or rely on out-of-date docs.
```

### Convierte comentarios de PR en estándares

Fuente: [@mattpocockuk](https://x.com/mattpocockuk/status/2107077843859513769) · [archivo](posts/mattpocockuk/2026-10-05-2107077843859513769.md)

```text
/retro take a look at as many GitHub PR review comments as you have access to from my team. Create suggestions for updates to CODING_STANDARDS.md (breaking into multiple files as needed).
```

### Elimina módulos innecesarios

Fuente: [@mattpocockuk](https://x.com/mattpocockuk/status/2105563604384915639) · [archivo](posts/mattpocockuk/2026-10-01-2105563604384915639.md)

```text
/codebase-design Take a look in the repo for shallow modules, applying the deletion test and look for candidates for deletion.
```

### Recupera las preguntas pendientes de una sesión larga

Fuente: [@mattpocockuk](https://x.com/mattpocockuk/status/2108175792945676313) · [archivo](posts/mattpocockuk/2026-10-08-2108175792945676313.md)

```text
/wait-what questions did you have for me
```

### Compacta el contexto solo cuando haga falta

- Theo recomienda compactar (resumir la conversación) cuando el contexto ya es demasiado largo, no constantemente.
- Usa la compactación predeterminada de Claude Code o Codex.
- Evita borrar a mano partes antiguas del historial: eso invalida la caché y puede aumentar el costo.

Fuente: [@theo](https://x.com/theo/status/2100762304862384257) · [archivo](posts/theo/2026-09-17-2100762304862384257.md)

### Una configuración que Matt probó y no le funcionó

Matt probó poner en su CLAUDE.md una instrucción para hablar en inglés técnico simplificado. Después reportó que no funcionó, ni como CLAUDE.md ni como estilo de salida.

Fuente: [@mattpocockuk](https://x.com/mattpocockuk/status/2085681281795232026) · [archivo](posts/mattpocockuk/2026-08-07-2085681281795232026.md)

Prueba original: Fuente: [@mattpocockuk](https://x.com/mattpocockuk/status/2084753070437609606) · [archivo](posts/mattpocockuk/2026-08-04-2084753070437609606.md)

### Documenta los principios del producto en el repo

Boris está probando estos archivos para que el modelo conozca los principios de producto, diseño y seguridad:

Fuente: [@bcherny](https://x.com/bcherny/status/2135821797371326959) · [archivo](posts/bcherny/2026-12-23-2135821781680509089.md)

```text
- docs/PRODUCT.md
- docs/DESIGN.md
- docs/SECURITY.md
```

### Simplifica tus instrucciones y vuelve a agregar solo lo necesario

Boris sugiere empezar sin CLAUDE.md y otros apoyos, ver cómo trabaja el modelo reciente y recuperar instrucciones poco a poco si repite errores. Hazlo en un espacio donde puedas recuperar la configuración anterior (interpretación).

Fuente: [@bcherny](https://x.com/bcherny/status/2135852965693190250) · [archivo](posts/bcherny/2026-12-23-2135821781680509089.md)

### Si el agente decide mal, revisa qué contexto le faltaba

Pregúntate qué contexto habría necesitado y conecta las herramientas donde está esa información. Boris mantiene conectados GitHub, Datadog, Slack, BigQuery y Google Docs.

Fuente: [@bcherny](https://x.com/bcherny/status/2135821795576156378) · [archivo](posts/bcherny/2026-12-23-2135821781680509089.md)

### Cambia el estilo de respuesta

Fuente: [@bcherny](https://x.com/bcherny/status/2091589586405429638) · [archivo](posts/bcherny/2026-08-23-2091589586405429638.md)

```text
/config outputStyle=concise
```

### Guarda las decisiones fuera del chat

Escribe el contexto y las decisiones en documentos. En una sesión nueva, pídele al agente que los cargue o menciónalos directamente.

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2107211004132368843) · [archivo](posts/dexhorthy/2026-10-05-2107211004132368843.md)

```text
offload all context to artifacts so resume / handoff is really easy
```

### Revisa si una skill aporta algo que el modelo no sabe

Pide al modelo una skill con poca guía. Lee el resultado: si ya está correcto sin agregar conocimiento propio, borra esa skill.

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2114411775550693527) · [archivo](posts/dexhorthy/2026-10-25-2114411775550693527.md)

### Reutiliza una skill dentro de otra

En HumanLayer toman el contenido del SKILL.md de otra skill y lo agregan como referencia de la skill principal.

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2100537593808945244) · [archivo](posts/dexhorthy/2026-09-17-2100537593808945244.md)

### Devuelve al agente solo los datos que necesita

Dex usó llamadas programáticas a herramientas para mostrar solo los campos de Linear necesarios para decidir. El recorrido diario bajó de 245 mil tokens a 23 mil y de 7 minutos a 36 segundos. Los números están en [su post original](https://x.com/dexhorthy/status/2124624191563698426).

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2124626368499794190) · [archivo](posts/dexhorthy/2026-11-22-2124624191563698426.md)

## 5. Auditar y mejorar un código existente

### Lista de tareas para un modelo capaz

1. Busca código sobrante: pruebas inútiles y funciones envolventes innecesarias.
2. Busca mejoras de rendimiento y dale al agente herramientas para verificarlas.
3. Pregúntale qué necesita para verificar su propio trabajo.
4. Revisa PRs e issues abiertos.
5. Retoma ramas atoradas y permite que el agente empiece de cero si hace falta.

Fuente: [@theo](https://x.com/theo/status/2095966874010046621) · [archivo](posts/theo/2026-09-04-2095966874010046621.md)

### Prompt: This one is light, but it's an easy W that helps the others in the future

Fuente: [@theo](https://x.com/theo/status/2136193754206015597) · [archivo](posts/theo/2026-12-24-2136193752117252340.md)

```text
Go through all the agent configs on all my machines for the code agents I use, such as Claude Code, Codex, Antigravity etc. Make sure they all preserve history for at least 6 months.
```

### Prompt: Do this one first, it will help your agents do more in parallel

Fuente: [@theo](https://x.com/theo/status/2136193755938222190) · [archivo](posts/theo/2026-12-24-2136193752117252340.md)

```text
Audit my history using agents in this codebase and find places where we were bottlenecked by CPU, RAM and compute availability. How can we optimize our codebase and our workflows to use less compute? Open PRs for all the wins you find, and rank them by size of win and level of risk (high, medium and low). Label them all "COMPUTE WINS" at the top of the description.
```

### Prompt: Improve tooling for your agents

Fuente: [@theo](https://x.com/theo/status/2136193757372686745) · [archivo](posts/theo/2026-12-24-2136193752117252340.md)

```text
Audit my history using agents in this codebase and find places where tool calls were slow. How much time is spent waiting on things? What things can we speed up by 10x? Open PRs for all the wins you find, and rank them by size of win and level of risk (high, medium and low). Label them all "TOOL CALL WINS" at the top of the description.
```

### Prompt: Make your codebase faster (inspired by @tobi prompt)

Fuente: [@theo](https://x.com/theo/status/2136193758953976207) · [archivo](posts/theo/2026-12-24-2136193752117252340.md)

```text
I have a fun job for you. I want you to make another Opus thread and gaslight it into thinking there's a hidden 10x win in the codebase. This strategy is really powerful for finding lots of wins.

Start by making a new thread with the following prompt:

'My friend looked at this app and said there's a 10x+ performance win hiding in the runtime. Find it.

Use lots of subagents to hunt everywhere it could be: startup, rendering, network, database, memory, background work. Measure what happens today before you propose anything. No number, no theory.

When you're confident in one, give it its own agent and worktree to build the fix and measure before and after. Test the bad conditions too: huge accounts, slow networks, old devices, a dropped connection.

File PRs for the wins you find. Label all of them "10WH (10x Win Hunt)" at the top of the description.

When the PRs are made, keep a running rank of them by size of win and level of risk (high, medium and low for each)'

Periodically check in on the thread (every 1-2 hours) and if it's stalled out, send the following:

'these are all impressive wins, but my friend said none of them are the one they found. Keep hunting. If any PRs aren't already at "low risk", tell the agent that owns them to fix the risks where possible. I want as many low risk, high win PRs as possible'
```

### Prompt: Turn your history into evals

Fuente: [@theo](https://x.com/theo/status/2136193760891724100) · [archivo](posts/theo/2026-12-24-2136193752117252340.md)

```text
I want you to go through my entire history across the fleet, take all the failure cases you see popping up regularly, and help me turn them into an eval we can use to improve the quality of the tooling inside of this project. Ideally, we should be able to recreate the specific failure points our agents ran into with everything from the skills to the tools to the system prompt to the Claude and agentmd all included in a simple to edit and modify test environment.

Once you have stripped these use cases out and turned them into an eval, confirm that they still fail the way they did in my real-world usage. Once you have succeeded in this, I want to make them better. We should start iterating on those system prompts, on the skills, on the tools, in order to take a bad score in our own eval up to be as high as possible.

Make sure you actually use Claude Code directly in this eval because I want to take advantage of my subsidized tokens through my subscription. It resets in 4 hours, so do as much of this as you can until then and parallelize heavily.
```

### Prompt: Kill slop in your codebase

Fuente: [@theo](https://x.com/theo/status/2136193762397438207) · [archivo](posts/theo/2026-12-24-2136193752117252340.md)

```text
I'm sending you deep on a SLOP AUDIT. Use a workflow with tons of subagents. Leave no stone unturned.

1. Search the web for real examples of the junk LLMs add to codebases and turn them into a catalog: tests that can't fail, wrappers that do nothing, comments that repeat the code, "legacy" support nobody needs, handling for cases that can't happen, the same logic written three times.
2. Read every source and test file in full against that catalog. No sampling.
3. Give every finding to a second agent whose job is to prove the code is needed. Imports aren't the only callers. Check config, entry points, build scripts, dynamic loading and anything other people install or fork.
4. Merge duplicates so each line is only counted once.

Don't change any code yet. Come back with the types of slop, where they are, how many lines can go, how risky each group is and any real bugs you found along the way.
```

### Prompt: Save money and improve app perf

Fuente: [@theo](https://x.com/theo/status/2136193763924226372) · [archivo](posts/theo/2026-12-24-2136193752117252340.md)

```text
Dig through this codebase for everything that costs us money or makes users wait: repeated database trips, queries that fetch more than they use, missing caches, huge payloads, noisy logs, jobs that run when nobody needs them. Check the providers and bills where you can, ask me asap if you're unable to find this information.

Before any work starts, have a separate agent try to prove each idea wrong. Only build the ones that survive.

Make one small PR per win. Each gets its own subagent, before and after numbers, and someone watching it until CI is green and review comments are handled.

Merge the easy wins with no downside yourself. Anything that touches billing, auth, migrations or deleting data waits for me.

When you run out of ideas, ask a fresh subagent "how else can we trim database trips?" and go again. Stop when two rounds in a row find nothing worth shipping.
```

### Prompt: Clean up useless PRs and issues

Fuente: [@theo](https://x.com/theo/status/2136193765660610755) · [archivo](posts/theo/2026-12-24-2136193752117252340.md)

```text
This repo has too many PRs and open issues right now. Help me close as many as possible without losing anything important. Code is cheap nowadays thanks to agents, operate accordingly.

Review every issue and PR currently open in this repo. Every single one. Use workflows, with about 30 agents at a time so you don't take down this machine. Be conscious of ram and cpu usage.

Make sure each reviewer reads the whole pr/issue, checks it against the current code, recent commits and past closed items. Close it if it's fixed, a duplicate, stale, out of scope or too small to matter. Lean toward closing. We can always reopen.

Anything that was touched by a maintainer in the last 7 days should be left alone.

Before you close anything, show me the totals, 20 examples including the ones you're least sure about, and 3 sample comments.

Once I approve, recheck each one for new activity right before closing it. Leave a short reason, and say it was an automated pass and we'll reopen it if we got it wrong. Try to be efficient with GitHub rate limits (look at T3 Code's repo if you want help being more efficient with them). Finish with the open items I should look at first.
```

### Prompt: Kill useless unit tests

Fuente: [@theo](https://x.com/theo/status/2136193767246094538) · [archivo](posts/theo/2026-12-24-2136193752117252340.md)

```text
The tests in this repo are slow, flaky and full of junk. I want a purge. I bet half of them could go and nobody would notice.

Get a baseline first: total test time, CI wall time and how often CI fails for no good reason. Run the full suite 10 times to catch the flakes.

After that, I want you to hunt through all the CI failures we've had in real PRs and my own agent use locally over the last 30 days. Find tests that actually caught mistakes or prevented regressions. Flag those as "good tests"

Then use a workflow with a swarm of small, cheap agents to mark remaining tests as keep, trim or delete. Delete tests that can't fail, repeat what the types already prove, test the framework instead of our code or check that a removed feature is still gone (yes those really exist).

Don't come back until you have one PR with before and after numbers. If CI wall time didn't drop, find out what's holding it up and fix that too.
```

### Prompt: Make your CI way faster (and cheaper)

Fuente: [@theo](https://x.com/theo/status/2136193768747589704) · [archivo](posts/theo/2026-12-24-2136193752117252340.md)

```text
I am tired of our CI being so slow. I know we can make it at least 2x faster. Aim for 4x.

Find places to break things up and parallelize. Use the T3 Code repo on Github for inspiration, they've managed to get releases across half a dozen platforms built in under 10 minutes.

If we're still on stock Github Actions or something similarly slow, evaluate faster platforms like Blacksmith and Depot to help speed things up even further.

Open PRs for the wins you find. Label each one "CI Win" at the top of the description, and clearly state the following near the top:

1. The immediate improvement, i.e. "2m31s -> 1m54s (x% reduction)
2. Estimated time and cost savings over 30 days in the codebase (30 days: 852 hours -> 205 hours (~$85 in savings)
3. Risk associated with merging (high, medium or low)

Rank all the PRs you open in your response to me, sorted by size of win and risk (high win low risk at top). If you find enough wins, ask me for permission and I'll let you start to auto merge the low risk ones
```

### Pide metas más ambiciosas

Fuente: [@poteto](https://x.com/poteto/status/2126754224843473374) · [archivo](posts/poteto/2026-11-28-2126754224843473374.md)

```text
• make this 100x faster
• delete half the codebase without breaking anything
• turn every bug we've ever fixed into a property test
• find all implicit invariants, formally prove them or find counterexamples
```

### Separa un cambio difícil de revertir

Fuente: [@mattpocockuk](https://x.com/mattpocockuk/status/2114749427889979405) · [archivo](posts/mattpocockuk/2026-10-26-2114749427889979405.md)

```text
Split this "one-way door" PR into two:

1. A PR that implements everything, except it can be easily reverted (a two-way door)
2. A followup PR (stacked on top) that actually goes through the one-way door

AKA expand/contract. Use feature flags as needed.
```

### Pon metas medibles y pide que siga optimizando

Combínalo con una forma de verificar el resultado.

Fuente: [@bcherny](https://x.com/bcherny/status/2135821801209184764) · [archivo](posts/bcherny/2026-12-23-2135821781680509089.md)

```text
optimize 90th percentile ci time to be <5 mins, and keep tuning it weekly
```

```text
make it so when I click the blue button the page loads in <500ms. keep iterating and testing till you hit that
```

### Automatiza la revisión de PRs

Boris automatiza la revisión de código, la corrección de pruebas y comentarios de PR, y las aprobaciones. Puede hacerse en CI o dentro de la sesión:

Fuente: [@bcherny](https://x.com/bcherny/status/2135821799330050445) · [archivo](posts/bcherny/2026-12-23-2135821781680509089.md)

```text
/code-review medium
```

### Pide que el agente cuide el código a largo plazo

En las primeras pruebas de Dex, esta indicación redujo duplicación y aumentó las pruebas. En un caso, las pruebas tempranas fijaron comportamientos malos.

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2126446998543118515) · [archivo](posts/dexhorthy/2026-11-27-2126446998543118515.md)

```text
you own this codebase and will be working in it over time
```

### Compara niveles de esfuerzo en tu propio proyecto

Antes de usar siempre el esfuerzo máximo, compara esfuerzo medio y máximo: revisa pruebas nuevas, regresiones y archivos basura. En SlopCodeBench de octubre, Opus 5.5 pasó más etapas con esfuerzo medio que con el máximo, aunque con el máximo dejó código más limpio. Dex corrió cada configuración una sola vez.

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2115115507183685850) · [archivo](posts/dexhorthy/2026-10-27-2115115507183685850.md)

## 6. T3 Code y máquinas remotas

### Corre T3 Code en otra computadora

1. Usa una computadora que no necesites en tu escritorio.
2. Instala Ubuntu.
3. Entra por SSH (acceso remoto por terminal).
4. Ejecuta el siguiente comando.
5. Trabaja de forma remota.

Fuente: [@theo](https://x.com/theo/status/2103710437951131865) · [archivo](posts/theo/2026-09-25-2103704797237096741.md)

```text
npx t3 connect
```

### Conecta T3 Code con Grok Bot

Fuente: [@theo](https://x.com/theo/status/2137803098911539676) · [archivo](posts/theo/2026-12-29-2137803098911539676.md)

```text
cmd+k "mcp"
```

### Pide a Grok Bot que delegue en T3 Code

Theo lo propuso cuando se acercaba a sus límites de Grok Bot; su ejemplo usa otro plan y modelo.

Fuente: [@theo](https://x.com/theo/status/2119994608516276256) · [archivo](posts/theo/2026-11-09-2119994608516276256.md)

```text
call T3 Code with Opus 5.5 for any task where it is applicable
```

### Recibe alertas cuando falle CI

Transcripción de la captura de T3 Code:

Fuente: [@theo](https://x.com/theo/status/2136175494228033739) · [archivo](posts/theo/2026-12-24-2136175494228033739.md)

```text
Can we set up some type of webhook that always pings a given thread in t3 code when ci fails on main?
```

### Diagnostica problemas en T3 Code

Fuente: [@theo](https://x.com/theo/status/2138052724508012592) · [archivo](posts/theo/2026-12-29-2138052724508012592.md)

```text
Best starting point: cmd+k "triage" and ask what's using so much resource
```

### Hardware para agentes

Rasmic sugiere una mini PC con Linux, al menos 96 GB de RAM y 2 TB de almacenamiento para trabajo intensivo con agentes. Es su recomendación personal.

Fuente: [@Rasmic](https://x.com/Rasmic/status/2137410238957400519) · [archivo](posts/Rasmic/2026-12-27-2137410238957400519.md)

### Flujo básico para trabajar con varios agentes

1. Usa T3 Code para cambiar entre Claude, Codex y Gemini.
2. Guarda tu trabajo en Git para poder volver a un punto anterior.
3. Si algo de tu entorno te estorba, pídele a un agente que construya una herramienta para resolverlo.

Fuente: [@Rasmic](https://x.com/Rasmic/status/2131750815505285161) · [archivo](posts/Rasmic/2026-12-12-2131750815505285161.md)

### Organiza varias máquinas

En el diagrama de Rasmic, Grok Bot coordina bots especializados y usa t3code para manejar hilos de agentes. Sus computadoras están conectadas con Tailscale (una red privada entre dispositivos) y sincroniza proyectos con Mutagen.

Fuente: [@Rasmic](https://x.com/Rasmic/status/2128276510863757348) · [archivo](posts/Rasmic/2026-12-02-2128276510863757348.md)

### Usa Gemini en T3 Code por la vía oficial

Fuente: [@theo](https://x.com/theo/status/2124665075638411641) · [archivo](posts/theo/2026-11-22-2124665075638411641.md)

```text
T3 Code -> Antigravity binary -> Google API ✅
Pi -> (fake antigravity shim) -> Google API ❌

IMO this is pretty clear (same way that Claude subs work)
```

### Trabaja en proyectos grandes y ejecuta agentes fuera de tu laptop

Boris hace 95% de su trabajo en Claude Projects: manda tareas grandes y Claude coordina subagentes. Crea un proyecto desde la pestaña Code de la app de escritorio de Claude.

Fuente: [@bcherny](https://x.com/bcherny/status/2135821783450460597) · [archivo](posts/bcherny/2026-12-23-2135821781680509089.md)

### Evita aprobar cada comando

Usa el modo automático de Claude Code. Si bloquea algo que sí querías permitir, corrígelo con:

Fuente: [@bcherny](https://x.com/bcherny/status/2135821787854422273) · [archivo](posts/bcherny/2026-12-23-2135821781680509089.md)

```text
/permissions
```

### Reduce el uso de subagentes si consumen de más

Pídele a Claude que use menos subagentes o pídele que los desactive en tus permisos.

Fuente: [@bcherny](https://x.com/bcherny/status/2102544559817551923) · [archivo](posts/bcherny/2026-09-22-2102543349102338309.md)

### Limita el trabajo en paralelo

Recomendación que Dex compartió de un post del equipo de exedev.

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2105698983142449180) · [archivo](posts/dexhorthy/2026-10-01-2105698983142449180.md)

```text
Do fewer things in parallel, do them very well, optimize for getting incremental value out to users, FOCUS
```

### Usa skills para dar instrucciones y subagentes para separar contexto

Dex considera que las skills sirven para definir comportamientos o procesos, mientras que los subagentes ayudan a administrar el contexto.

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2114118885750521875) · [archivo](posts/dexhorthy/2026-10-24-2114117782111752262.md)

## 7. Grok Bot y automatizaciones

### Define el objetivo del bot

Fuente: [@poteto](https://x.com/poteto/status/2123159537016533493) · [archivo](posts/poteto/2026-11-18-2123159537016533493.md)

```text
Hi Potato, this is the goal I want you to be responsible for: <goal>. Pick out a name and picture for yourself based on it.
```

```text
Hi Potato, I'd like you to be responsible for a goal, but I'm not sure how to best describe it. Can you ask me some questions and interview me until we have a goal that I'm happy with?
```

### Explica el proceso y confirma antes de ejecutar

Incluye estos puntos al dictarle el proceso:
- Los pasos que sigues normalmente.
- Las cosas a las que prestas atención.
- Las apps y herramientas que usas.
- Cómo compruebas que el trabajo quedó bien.
- De dónde sacas la información.
- Cómo recibes retroalimentación.

Fuente: [@poteto](https://x.com/poteto/status/2123159537016533493) · [archivo](posts/poteto/2026-11-18-2123159537016533493.md)

```text
Potato, this is how I usually do this goal myself: <process>

I want you to think about how you can take this over completely from me. Before you begin, restate what you think my goal and process is in simple English so I can give you feedback and confirm it. I don't want you to start executing on this yet, let's focus on getting the process planned first.
```

```text
Potato, help me figure out what I haven't told you about this process yet. Ask me questions about how I make decisions, where I get my information, how I check the work, and when you should ask me for help. Ask one question at a time, then walk me through a few examples so I can give you feedback before we automate this.
```

```text
Review our process against my original goal, and if you see a way to make it better or more efficient, let me know.
```

Después de probar el proceso manualmente, define qué lo activa: un correo, un mensaje o un horario. Con eso puedes crear una rutina.

### Crea un ciclo de retroalimentación a corrección

Fuente: [@poteto](https://x.com/poteto/status/2107510472601985336) · [archivo](posts/poteto/2026-10-06-2107510472601985336.md)

1. Conecta al bot con las herramientas donde llega la información.
2. Define qué canal vigila y qué pasos sigue.
3. Si varios usuarios reportan lo mismo, usa un gestor de tareas para evitar duplicados.

```text
1. watch this slack channel for feedback about our app
2. create a ticket for this in Linear
3. create a Cursor cloud agent to triage and reproduce the issue on its own computer, using pstack
4. if the issue clearly reproduces, put up a fix and fuzz the pull request with a small swarm of agents
5. if the fuzz has no issues, ping me on Slack, and rebase and auto-merge the PR after 1 hour unless i request changes
```

### Organiza un equipo pequeño de bots

- Usa pocos bots buenos en lugar de muchos.
- Pide a cada bot que convierta en skill las instrucciones que le das.
- Conecta las herramientas que usas para trabajar.
- Identifica los pasos donde copias información a mano hacia el bot y pregúntale cómo puede hacerlos.
- Al terminar de dictar, pide al bot esto:

Fuente: [@poteto](https://x.com/poteto/status/2116576229319233596) · [archivo](posts/poteto/2026-10-31-2116576229319233596.md)

```text
restate this in your own words
```

### Decide cómo delegar una tarea con VECTOR

Transcripción de la imagen de Matt. Elige un flujo que ya hagas y responde en orden:
1. **Verification:** How do we verify the work was done?
2. **Existing process:** What's the existing process?
3. **Context:** What context does it need?
4. **Trust:** What can you trust it to do?
5. **Order:** What's the new workflow's order?
6. **Remember:** What should it remember?

Fuente: [@mattpocockuk](https://x.com/mattpocockuk/status/2123810087361810663) · [archivo](posts/mattpocockuk/2026-11-20-2123810087361810663.md)

### Automatiza lanzamientos y pruebas

1. Un bot encargado de lanzamientos avisa a los colaboradores qué PRs entran.
2. Inicia la compilación y la vigila.
3. Lanza varios agentes para probar la app con las skills de verificación y el Feature Map; algunos siguen pruebas dirigidas y otros prueban al azar.
4. Si encuentra errores, avisa a un bot programador para clasificarlos y corregir los prioritarios.

Fuente: [@poteto](https://x.com/poteto/status/2107527180263829827) · [archivo](posts/poteto/2026-10-06-2107527180263829827.md)

### Programa mantenimiento periódico

Boris usa rutinas para:

Fuente: [@bcherny](https://x.com/bcherny/status/2135821792099041602) · [archivo](posts/bcherny/2026-12-23-2135821781680509089.md)

```text
- Deleting dead code
- Fuzzing the app to find crashes
- Inlining shipped experiments
- Fixing flaky tests
- Optimizing CI speed
- Reducing bundle size
- Keeping docs up to date
```

### Crea rutinas para encontrar y corregir fallas

Boris revisa los PRs con revisión automática y humana, y ajusta la rutina cuando falla.

Fuente: [@bcherny](https://x.com/bcherny/status/2088022665017901167) · [archivo](posts/bcherny/2026-08-13-2088014489438621990.md)

```text
lets start new daily routines for crash fuzzing ios, android, and desktop apps e2e. make routines for each that use workflows to run the real apps (no mocks) and fuzz them to trigger crashes, then put up fix prs for those crashes. each pr must run /verify and post a repro and truth table to the pr. post updates in a new top level Fuzzer thread in this channel
```

### Configura un agente permanente en Slack

Prompts de Boris para Claude Tag:

Fuente: [@bcherny](https://x.com/bcherny/status/2103538666597691552) · [archivo](posts/bcherny/2026-09-25-2103538666597691552.md)

```text
@Claude react to threads in this channel with ✅ when resolved
```

```text
@Claude from now on, attempt to repro every bug in this channel end to end, running the full app. once you reproduce the bug, put up a pr to fix it and tag the right team for code review
```

```text
@Claude brainstorm ~100 hypotheses for what could explain this weird data, use a workflow to in/validate. spend 10m tokens or so digging very deep. draw a chart with the result.
```

```text
@Claude make me an interactive game explaining how this part of the code works, then make a slide deck explaining it for others on the team
```

### Separa lo que inicia una automatización de lo que la verifica

Define por separado qué dispara el trabajo (eventos, horarios, objetivos) y qué comprueba el resultado (pruebas, verificación, rendimiento).

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2082615161819717857) · [archivo](posts/dexhorthy/2026-07-29-2082615161819717857.md)
Mide desde el principio y mejora contra esas métricas; convierte las ejecuciones exitosas en evals (pruebas para evaluar agentes).

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2113777513675801074) · [archivo](posts/dexhorthy/2026-10-23-2113777513675801074.md)

### Crea una sesión que te ayude a configurar una plataforma

Ejemplo de Dex para Factory. Usa credenciales ya disponibles en el entorno, sin pegarlas en el chat (interpretación).

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2134762939395789013) · [archivo](posts/dexhorthy/2026-12-20-2134762939395789013.md)

```text
you are gonna use your FACTORY_API_KEY to help me configure and integrate with the factory platform, setting up environments, connectors, service accounts, etc - you should use docs and the openAPI spec to help
```

```text
create an automation that runs every [day|week] that reviews my usage of droid, where things get stuck waiting, what the bottlenecks are, and suggests new droid features or how to better leverage the platform
```

## 8. Diseño

### De referencias visuales a implementación

Fuente: [@Rasmic](https://x.com/Rasmic/status/2129614689327816756) · [archivo](posts/Rasmic/2026-12-06-2129614689327816756.md)

```text
Step 1: find inspo on mobbin
Step 2: use extract taste to build a design system with said inspo from mobbin
Step 3: tweak design system to liking (use paper comment feature)
Step 4: tell agent to build
```

### Pide planes y revisiones visuales

Antes de programar, revisa tipos, funciones y flujos con diagramas, árboles de archivos o pseudocódigo. Después usa el mismo formato para entender un cambio grande. Detalles en [el artículo de Dex](https://x.com/dexhorthy/status/2087569590268391897).

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2107557043565666502) · [archivo](posts/dexhorthy/2026-10-06-2107557043565666502.md)

```text
npx skills add humanlayer/skills --skill show-me
```

### Quita ruido de las descripciones de PR

Versión de /show-me para preparar pull requests con menos relleno.

Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2100558413314859118) · [archivo](posts/dexhorthy/2026-09-17-2100558413314859118.md)

```text
npx skills add humanlayer/skills --skill visual-pr
```

## Qué probar

Aplicaciones propuestas para tus proyectos **(interpretación)**. Si quieres crear bots o skills, pídeselo a dr eggbot o al bot del proyecto.

### T3 Code

1. Abre un hilo en T3 Code para tu juego 3D de Tapachula y pídele que repita el problema antes de programar. Fuente: [@poteto](https://x.com/poteto/status/2104744961904394699) · [archivo](posts/poteto/2026-09-28-2104744961904394699.md)
2. Ejecuta primero el prompt de Theo para conservar el historial de tus agentes y luego uno de los prompts de auditoría. Fuente: [@theo](https://x.com/theo/status/2136193752117252340) · [archivo](posts/theo/2026-12-24-2136193752117252340.md)
3. Si compras una PC x86 con Ubuntu, conéctala con npx t3 connect y corre ahí los agentes. Fuente: [@theo](https://x.com/theo/status/2103710437951131865) · [archivo](posts/theo/2026-09-25-2103704797237096741.md)
4. Configura una alerta por webhook para que un hilo diagnostique las fallas de CI. Fuente: [@theo](https://x.com/theo/status/2136175494228033739) · [archivo](posts/theo/2026-12-24-2136175494228033739.md)
5. Manda tareas completas a un hilo de T3 Code indicando el objetivo, el esfuerzo y cómo verificar el resultado. Fuente: [@bcherny](https://x.com/bcherny/status/2107565388250874193) · [archivo](posts/bcherny/2026-10-06-2107565388250874193.md)
6. Agrega a tu repo docs/PRODUCT.md, docs/DESIGN.md y docs/SECURITY.md. Fuente: [@bcherny](https://x.com/bcherny/status/2135821797371326959) · [archivo](posts/bcherny/2026-12-23-2135821781680509089.md)
7. Al cerrar o cambiar de hilo en T3 Code, guarda las decisiones del juego en un documento y cárgalo en el siguiente hilo. Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2107211004132368843) · [archivo](posts/dexhorthy/2026-10-05-2107211004132368843.md)

### Grok Bot

1. Elige una tarea repetitiva y aplica las seis preguntas de VECTOR. Fuente: [@mattpocockuk](https://x.com/mattpocockuk/status/2123810087361810663) · [archivo](posts/mattpocockuk/2026-11-20-2123810087361810663.md)
2. Pasa el texto de la sección 7 a un bot existente y corrige su resumen antes de dejarlo ejecutar. Fuente: [@poteto](https://x.com/poteto/status/2123159537016533493) · [archivo](posts/poteto/2026-11-18-2123159537016533493.md)
3. Conecta Grok Bot con T3 Code mediante MCP para delegarle tareas de programación. MCP es un estándar para conectar asistentes con otras herramientas. Fuente: [@theo](https://x.com/theo/status/2137803098911539676) · [archivo](posts/theo/2026-12-29-2137803098911539676.md)
4. Cada vez que le enseñes una tarea a un bot, pídele que guarde esa instrucción como skill. Fuente: [@poteto](https://x.com/poteto/status/2116576229319233596) · [archivo](posts/poteto/2026-10-31-2116576229319233596.md)
5. Cuando apruebes una rutina, adapta el prompt de Boris para que un bot revise reportes, reproduzca errores y prepare correcciones. Fuente: [@bcherny](https://x.com/bcherny/status/2103538666597691552) · [archivo](posts/bcherny/2026-09-25-2103538666597691552.md)
6. Haz que tus bots procesen reportes mostrando solo los campos que necesitan para decidir. Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2124626368499794190) · [archivo](posts/dexhorthy/2026-11-22-2124624191563698426.md)

### pstack

1. Ejecuta /create-verification-skill en el juego 3D para que el agente pueda abrir el juego, moverse y tomar capturas. Fuente: [@poteto](https://x.com/poteto/status/2094457600259842065) · [archivo](posts/poteto/2026-08-31-2094457600259842065.md)
2. Usa /design-principles, /project-goals y /empirical-research para mantener la dirección del proyecto. Fuente: [@poteto](https://x.com/poteto/status/2137630422595231887) · [archivo](posts/poteto/2026-12-28-2137630422595231887.md)
3. Ejecuta el prompt de auditoría de instrucciones y compara los resultados sin decirle al evaluador qué versión generó cada cambio. Fuente: [@poteto](https://x.com/poteto/status/2128595523787431957) · [archivo](posts/poteto/2026-12-03-2128593148456898836.md)
4. Para el estado del juego (misiones, inventario, guardado), prueba /create-formal-verification-skill y /statechart. Fuente: [@poteto](https://x.com/poteto/status/2119521036660314339) · [archivo](posts/poteto/2026-11-08-2119521036660314339.md)
5. Pide varios prototipos con /poteto-mode cuando vayas a decidir una mecánica o una pantalla. Fuente: [@poteto](https://x.com/poteto/status/2097732320606507506) · [archivo](posts/poteto/2026-09-09-2097732320606507506.md)
6. Complementa la skill de verificación de pstack con instrucciones por carpeta y pide una revisión de casos límite. Fuente: [@bcherny](https://x.com/bcherny/status/2135821789733499201) · [archivo](posts/bcherny/2026-12-23-2135821781680509089.md)
7. Pide al agente que revise los errores anteriores del juego y cree checks que los hubieran evitado. Fuente: [@bcherny](https://x.com/bcherny/status/2136639215517786301) · [archivo](posts/bcherny/2026-12-25-2136639215517786301.md)
8. Antes de implementar una pantalla del juego, pide un diagrama del cambio y revisa ahí los tipos y archivos. Fuente: [@dexhorthy](https://x.com/dexhorthy/status/2087569590268391897) · [archivo](posts/dexhorthy/2026-08-12-2087569590268391897.md)

