# Extracción de principios — notas de lectura

Lectura secuencial del corpus: una cuenta a la vez, mes a mes. Ventana 2026-07-29 a 2026-12-29. Estas notas son el checkpoint; las citas finales se vuelven a comprobar contra los archivos `.md`.

Criterio: un principio se queda solo si hay evidencia de varios autores y de meses tempranos y tardíos. No se quedan trucos de una herramienta ni consejos de un solo modelo.

## Cuenta 1 — @mattpocockuk (412 archivos; julio–noviembre; diciembre: 0)

Leído: julio (20), agosto (127), septiembre (83), octubre (113), noviembre (69).

### Candidatos que Matt sostiene a lo largo de sus meses

1. **Alinear antes de implementar.** El modelo no lee la mente. Julio: wayfinder decide antes del spec. Agosto: "However good a model is, it's always going to have a communication barrier." Octubre: "Models will get smarter / The communication gap will stay the same size" y "They're not mind-readers, and never will be". Noviembre: explicar el *why*, no el *what*.

2. **El humano se queda con lo estratégico.** Julio: scope decisions need a human. Agosto: tactical vs strategic; "I agree that AI has largely eaten tactical programming. But I've seen no evidence that it can think strategically." Septiembre: "If you can't read code, you can't use AI to write code". Octubre: agents copy prior art; "you need a strategist driving them". Noviembre: "reading the code still appears essential".

3. **El código es el entorno del agente.** Agosto: "If your code sucks, your agent will too." Septiembre: codebase trajectory trends down. Octubre: "Code is the environment your agent operates in." Noviembre: verifiability over readability; "nuance tends to lead to slop".

4. **Restringir el espacio de diseño.** Agosto: make a class of error impossible with better design. Octubre: "make bad code unrepresentable"; abstractions + harsh lint rules; "black hole of success". Noviembre: ban useEffect; constrain APIs.

5. **Bucles de retroalimentación automáticos.** Julio: test seams agreed in planning. Agosto: more automated feedback loops. Septiembre: types, tests, version control. Octubre: tests, types, lint, boundary enforcement. Noviembre: "How do we make this change fully verifiable?"

6. **Revisión en capas.** Julio: LLMs bad at negative instructions; review turns them positive. Agosto: automated review + human review; "Did it build the right thing?" Septiembre: hide coding standards from implementer, enforce in review. Octubre: one-way vs two-way doors. Noviembre: humans review every one-way door.

7. **Convertir fallos repetidos en checks.** Agosto: CODING_STANDARDS.md + /code-review. Septiembre: /retro turns fuzzy rules into deterministic checks. Octubre: pre-commit file size; "Found an error? Do a /retro". Noviembre: "wtf is this crap... new lint rule".

8. **Documentos que se quedan viejos son un riesgo.** Agosto: specs are a cached representation; archive them. Code is source of truth. Octubre: ADRs for what code cannot say; specs stay out of the repo grep path. Noviembre: comments as excuses; move decisions to ADRs.

9. **Lenguaje de dominio compartido.** Julio: shared language cures jargon. Agosto: "Domain language is unbelievably powerful". Septiembre: ubiquitous language. Octubre: GLOSSARY.md. Noviembre: DDD "never been more powerful".

10. **Planear a la fidelidad correcta.** Julio: waterfall = planning at the wrong fidelity. Octubre: tiny diff → one-shot; medium → grill; don't start with wayfinder. Noviembre: plan at the right fidelity; prototypes.

11. **El entorno importa más que el modelo de la semana.** Agosto: remote boxes. Septiembre: "Focus on the harness, and improving the environment". Octubre: debuggable dev server vs model gap. Noviembre: "improving the environment the model operates in".

12. **Determinismo donde se pueda.** Agosto: deterministic orchestrator beats agent orchestrator. Octubre: "Always choose determinism where determinism is an option".

13. **Empezar pequeño y ampliar la confianza.** Septiembre: software factory tiny, one issue per day (citando a Dex).

14. **Contexto corto y navegable.** Agosto: smart zone ~150k; grep hygiene. Octubre: AGENTS.md token inefficiency; files over 5k tokens.

### Descartados o débiles en Matt (aún no cruzados)

- ASD-STE100 / tono: Matt lo prueba en agosto y dice que no funcionó. No es un principio estable.
- Skills concretas (/grill-me, /wayfinder): son el método de Matt, no un principio transversal hasta ver a otros.
- Effect, Redux, Foldkit: elección de stack, no principio.
- "Readability is a nicety": Matt lo dice en noviembre; hay que ver si otros coinciden o chocan (Dex pide entender el sistema).
- Happy hour prompts / vibe coding: no es un principio de calidad.

### Huecos

Matt no tiene posts de diciembre en esta recolección. La evidencia tardía de Matt llega hasta el 25 de noviembre.

## Cuenta 2 — @theo (1.395 archivos; julio–diciembre)

Leído: julio (19), agosto (163), septiembre (258), octubre (348), noviembre (296), diciembre (311). Texto propio de cada post, mes a mes. Los hilos citados de otras personas no cuentan como evidencia de Theo salvo que él los endose.

### Candidatos que Theo sostiene a lo largo de sus meses

1. **Dar al agente lo que necesita para verificar.** Septiembre: "Make sure you give it the tools it needs to verify it's changes." / "Ask it what it needs to verify it's own work." / "Give it what it needs to verify its work." Octubre: "Depends on the complexity of the problem and how well the model can verify results itself." Diciembre: prompts que bajan CI y evals sobre su propio uso.

2. **El código tiene que ser legible para el agente.** Julio: "If you architect your codebase correctly and can map changes in your head". Noviembre: "If the architecture is clear in the code base, the models should adapt accordingly." / "Can kind of tell how bad of a programmer is if they haven’t set up their codebase to make it easy for Claude to find the truth". Diciembre: "Generally speaking, your agents should be able to figure out a project by reading the code. If they can't, your code sucks and should be fixed."

3. **Convertir fallos repetidos en checks, skills o herramientas durables.** Agosto: "point agents at the diffs and ask “why didn’t we do it this way?”" / "put results in skills/markdown". Octubre: agentes reinventaron scripts de babysit de PRs; lint `noEmDashCopy`; hill climb de búsqueda con casos reales. Diciembre: webhook para que CI no quede roto; "You can prevent the slop, you just have to care enough to do it." (28 oct).

4. **Revisión por otro modelo, y el humano sigue mirando lo que importa.** Septiembre: AI review "is a very good filter of slop PRs"; "one of my review agents catches it". Octubre: council skill antes de merge; "If you have real users, you should have agents obsessively vetting every PR". Noviembre: Sol y Opus revisan el mismo código en paralelo. Diciembre: "Have it call another model to look at what it did and share a 2nd opinion." Contraejemplo: Fable metió un screenshot en un PR y no vio el bug (13 sep).

5. **Usar el producto y probar en el mundo real.** Septiembre: "If the developers aren't using the product as they introduce these things, it will fall apart faster than ever." Octubre: "Obsessive real world testing (and programmatic testing) helps as well, but it’s not enough. The nightly system helps". Diciembre: "Agents are fast to generate the code, but you still have to like try the app and make sure it works."

6. **Alinear cuando la idea no está clara.** Agosto: grill-me de Matt "helps a ton with getting agents aligned with my brain". Octubre: "I still really like Matt's grilling skill". Septiembre: "Generally speaking I think models should do what they're told to."

7. **No fiarse de la palabra del modelo.** Agosto: "Opus 5 seems good until you ship the code". Septiembre: leer código de IA "entirely differently from how we read human code". Noviembre: "do not trust ANYTHING your agents say about MCP". Diciembre: Opus/Astra/Neon no propusieron el recorte de espacio; "Read code (yes really)".

8. **El entorno y el bucle importan más que el truco de la semana.** Agosto–diciembre: Linux, máquinas remotas, triage que clona el código fuente, "obsessively maintain your garden". Diciembre: t3os construido a partir de evals de fallos reales de agentes. Theo también dice que la diferencia entre harnesses "is approaching 0" (9 nov) y que la gente piensa demasiado en compaction, memoria, routing y harnesses (10 dic). El principio que queda es el entorno operable, no un harness concreto.

9. **Cuidar y usar el producto.** Septiembre: software de gente desconectada de los usuarios "has never felt worse". Todo el corpus de T3 Code es dogfooding.

10. **Entender el sistema aunque no se lea cada línea.** Agosto: "Understanding the code and reading the code are different things". Septiembre: "Real software is larger than what your brain can comprehend." / "Learning to operate with partial understandings of systems is key". Octubre: "I have not read a single line of the code" en tsc-rs, pero con tests de conformidad y proyectos reales. Tensión con Matt, que insiste en leer el código. No se queda como "no leas"; se queda como "el entendimiento no es lo mismo que haber leído cada línea, y hace falta una forma de comprobar".

11. **Más autonomía pide más supervisión.** Septiembre: más autonomía "gives them the opportunity to make bigger mistakes without the right oversight."

12. **Varios modelos, sin roles fijos.** Julio: Fable y Sol en paralelo. Noviembre: "Defined roles and “agent” archetypes are so 2024". Diciembre: "Model hierarchies are overrated." Combinar modelos es práctica de Theo; el principio estable es la segunda opinión, no un organigrama de agentes.

### Descartados o débiles en Theo

- Rankings de modelos, límites de suscripción, drama de forks, T3 Code como producto: cambian de mes a mes.
- Linux/macOS y SSH: consejo de entorno de Theo; el principio transversal sería "el entorno del agente importa", si otros autores lo sostienen.
- "No leas el código": Theo lo dice en contextos concretos (tsc-rs) y en diciembre dice que leyó código para el recorte de SQLite. No es estable ni siquiera en él.
- Plan mode: el uso bajó y lo quitó; no es un principio.
- Software factory como producto: "Stop trying to build a software factory and start trying to turn yourself into one" (3 sep). Encaja con proceso propio, no con comprar una fábrica.
- Demos 3D: Theo dice que no representan el trabajo real de código (12 oct).

### Huecos

Theo habla mucho de producto y de modelos. La evidencia de principios está en respuestas cortas y en hilos de trabajo, no en ensayos.

## Cuenta 3 — @Rasmic (163 archivos; agosto–diciembre; julio: 0)

Leído: agosto (17), septiembre (39), octubre (27), noviembre (19), diciembre (61).

### Candidatos que Rasmic sostiene

1. **La fábrica es el flujo, las skills y el conocimiento del dominio.** Agosto: "a \"software factory\" is more about your workflows + skills + domain knowledge than it is some harness" y "your software factory should be harness agnostic". Septiembre: "My software factory = agents.md + 5 skills" / "A software factory should be harness / model agnostic". Noviembre: rstack "includes how i want work isolated, code written, and work verified". Diciembre: "If you plan on using AI to build software then you must have verification loops".

2. **Un verificador contra el que el agente pueda iterar.** Noviembre: Fable 5.2 como "test the new features, find where things fail, write code to fix and then run the loop". Diciembre: "You need a good verifier that your agent can loop work against" — preview, el agente prueba y graba, pass/fail, si falla itera, si pasa abre PR y revisa.

3. **Aislar el trabajo y revisar antes de mezclar.** Noviembre: rstack pide aislamiento, PRs revisados y preview links. Diciembre: "Use git to version control your apps" para volver al último checkpoint.

4. **El entorno de las máquinas importa.** Agosto: "I no longer use my macbook pro for agentic work" / Linux. Septiembre: agentes en caja Linux y Mac secundaria, SSH en ambos sentidos. Diciembre: para trabajo pesado, mini PC con Linux.

5. **Diseñar con referencias y un sistema, no a ciegas.** Octubre: diseñar con IA "when you have the right tools and workflow". Diciembre: inspo en Mobbin, sistema de diseño, comentarios, luego construir. "No more slop".

6. **Los modelos siguen saltándose instrucciones.** Diciembre: Astra "sometimes it oversteps on the instructions" y "will straight up skip steps". Encaja con no fiarse de la palabra del modelo.

7. **Siguen haciendo falta ingenieros.** Octubre: "models have gotten exceptional good, yes" / "you still need engineers (more than ever now)".

### Descartados o débiles en Rasmic

- Grok Bot, Bezalel, rstack, cliproxy: herramientas concretas.
- Rankings de modelos y fine-tuning de modelos abiertos: cambian y no son el principio.
- "3D is not a good judge of coding ability": útil como descarte de demos, no como principio de construcción.
- Reescribir la app entera (diciembre): consejo de un momento, no invariante.

### Huecos

Rasmic no tiene julio. Muchos posts son anuncios de producto. La evidencia de principios está en pocos posts densos (fábrica, rstack, verificador).

## Cuenta 4 — @poteto (566 archivos; julio–diciembre)

Leído: julio (5), agosto (148), septiembre (50), octubre (228), noviembre (58), diciembre (77). Texto propio de cada post, mes a mes. Los artículos de X embebidos en el dump cuentan como texto de Lauren cuando el post los publica.

### Candidatos que Lauren sostiene a lo largo de sus meses

1. **Verificación: el agente cierra el ciclo.** Julio: `/create-verification-skill` y feature map para que el agente use la app como un usuario. Agosto: "Verification is all you need"; "if an agent can't verify its own work, nothing else matters". Septiembre: tests alone are not sufficient; hay que correr el código. Octubre: "give your agent a way to verify its own work"; videos y screenshots como artefacto. Noviembre: "be empirical" / "prove empirically"; verificación empírica + formal en capas. Diciembre: "stop telling me \"it works.\" ... boot the game, verify it empirically".

2. **El código es memoria; el mal patrón se vuelve imposible.** Julio: refactorizar para que el código sea agent friendly. Agosto: "your codebase is a form of memory"; lint + terminar la migración. Octubre: "your codebase is memory"; "agents love extending what already exists"; inverse pyramid (código > análisis estático > prosa > revisión humana). Noviembre: "quick fixes considered harmful"; cada issue del juego → lint. Diciembre: "It is definitely possible ... to engineer a codebase in which agents write good code by default"; "make the easy thing the right thing".

3. **Shift left: cada corrección sube a arquitectura, lint o test.** Agosto: orden de valor (arquitectura, lint/test, skill, revisión humana). Octubre: `/correct`; "whenever you find yourself correcting your agent" implícito en el flujo. Diciembre: "whenever you find yourself correcting your agent, tell it to \"shift left\""; "extreme Shift Lefts".

4. **La prosa no se aplica sola.** Agosto: ban comments; comments as workaround. Octubre: "moving prose (comments, rules, agent.md, skills) into deterministic lint rules, better API design/types"; "a lint rule is far more effective". Diciembre: "most if not all of the unstructured text you have in your codebase is a liability"; eval de ablación; "delete as much unstructured text in your repo as possible".

5. **Alinear la intención antes de ejecutar.** Septiembre: restate in your own words; "just yap for 10 minutes over voice and then ask it to restate the problem and your goals". Octubre: `/in-your-own-words`; "being able to express your intent clearly is almost a superpower". Noviembre: restar goal y process en simple English antes de ejecutar. Diciembre: "you can only ask for what you can imagine"; aprender vocabulario de dominio.

6. **El humano diseña el entorno y se queda con la decisión.** Agosto: "you still want humans thoughtfully and intentionally steering"; "if you want to be able to steer them well, you need to know the code". Septiembre: "just having a big model doesn't fix everything ... you need to still care about your work". Octubre: "it's our job to design the environment so agents write good code"; "if your agent is writing bad code, that's on you". Diciembre: `/design-principles`, `/project-goals`; el humano sigue en el loop al principio.

7. **Planear con evidencia, no con un plan abstracto.** Agosto: planear con sketches y prototipos. Septiembre: "I don't believe in planning" en el sentido de plan mode; prototipar; no aceptar el primer diseño; "Don't overcook your plans when they're still abstract". Diciembre: "i like not having a spec and keeping it fluid and iterative"; llegar pronto a algo tangible que se pueda criticar.

8. **Determinismo donde se pueda.** Agosto: CLI en vez de markdown para verificación ("Build the Lever"). Octubre: "the more deterministic the better". Noviembre: "you don't need a software factory ... The more deterministic the better". Diciembre: "most of it should be deterministic and not only captured in rules or skills".

9. **Capas de comprobación, no una sola.** Octubre–noviembre: constraints, empirical verification, formal verification; "none of these catch everything on their own, but layered together, they catch a lot more". Diciembre: lista de técnicas (tipos, lints, tests, formal, runtime, evals) y juicio del agente solo para lo que ninguna herramienta decide.

10. **Convertir fallos repetidos en checks.** Agosto: "every weed you pull becomes a rule". Octubre: `/correct` busca el patrón y lo arregla con arquitectura, tipos y checks. Noviembre: "every time i found an issue in the code i asked bot to make a lint rule against it".

11. **El entorno y el harness importan.** Agosto: stack depurable; "giving agents the ability to verify their own work". Diciembre: "your choice of programming language is a form of a harness for your agent too"; "the language you choose is a form of agent harness".

12. **No fiarse de la palabra del modelo.** Septiembre: modelos "still often state things confidently without backing it up with data or actually reading the code". Diciembre: "stop telling me \"it works.\""

### Descartados o débiles en poteto

- Nombres de skills de pstack, cloud agents vs worktrees, Projects de Cursor, Grok Bot como producto: herramienta, no principio.
- Volumen de PRs: métrica de Lauren, no principio transversal.
- "Software factory": ella misma lo rechaza como término; el contenido útil es ingeniería determinista.
- Revisión adversarial: en noviembre dice que es "mostly a waste of tokens" frente a verificación empírica. Choca con Theo y con Boris. No se queda como "siempre revisa con otro modelo"; se queda, si acaso, como "una segunda opinión no sustituye correr el código".
- "Maintainability no importa": Lauren lo argumenta en octubre. Matt y Dex insisten en entender el sistema. No es estable entre autores.
- "No leas el código": Lauren dice que envía 30x sin leer cada línea, y también que lee el código como quien muestrea la línea. No es "no leas".
- pstack como plugin que desaparece: predicción de Lauren, no principio.

### Huecos

Julio de poteto tiene solo 5 archivos. La evidencia temprana fuerte empieza el 29–30 de julio (verificación, codebase agent friendly).

## Cuenta 5 — @bcherny (117 archivos; agosto–diciembre; julio: 0)

Archivos por fecha del nombre: agosto (37), septiembre (32), octubre (33), noviembre (3), diciembre (12).

### Candidatos que Boris sostiene

1. **Dar al agente una forma de comprobar su trabajo.** Agosto: "use a dynamic workflow to adversarial test every edge case in an iOS simulator". Septiembre: "attempt to repro every bug in this channel end to end, running the full app". Octubre: "How it should verify that it did the right thing"; "a way to measure its result". Diciembre: "I give Claude a way to check its work" / "This might be the one tip that is still as relevant today as it was a year ago." / "Your results will be way better if Claude can verify its work."

2. **Decir el objetivo, el esfuerzo y cómo verificar; no el procedimiento.** Octubre: "give Claude a goal, and it will figure it out" y los tres puntos (qué, cuánto esfuerzo, cómo verificar). Diciembre: prompt malo paso a paso vs "fix the root causes for all our flakies".

3. **Guardarraíles en el código de producción.** Septiembre: "lots of custom lint rules"; "Production code written by Claude should have a higher bar"; lint, tests, e2e, fuzzers, review. Diciembre: "Look at every past bug and regression, and implement the ci checks that would have prevented them. Prefer simple checks like using types and lint rules".

4. **Revisión automática, con el humano en lo crítico.** Agosto: adversarial code review "incredibly powerful"; también "As models improve, I suspect we won't need code review". Septiembre: "I read diffs when it's touching critical code". Octubre: "I could not imagine being productive without Claude Code Review". Diciembre: review, stewarding y approvals automatizados; "Claude's reviews are more thorough than a person's would have been". La revisión como filtro se sostiene; la predicción de que desaparecerá no.

5. **Verificación formal para las partes difíciles.** Septiembre: Lean y TLA+; modelar, encontrar contraejemplos, reproducir, arreglar. "It's not that the whole codebase is formally verified".

6. **El humano sostiene la barra.** Septiembre: "Your job is to hold the bar on code quality." Diciembre: "keeping you in the loop on key architectural decisions so you can guide it."

7. **Menos prosa de la que parece necesaria.** Septiembre: "Invest in your CLAUDE.md and skills". Diciembre: "Start by deleting your CLAUDE.md's and other scaffolding... Introduce it back bit by bit if you see Claude making the same mistakes repeatedly. Modern models need way less of this." Tensión interna: en diciembre también documenta PRODUCT.md, DESIGN.md y SECURITY.md. Lo estable es documentar principios de producto, no acumular instrucciones de procedimiento.

8. **Contexto y herramientas del trabajo real.** Diciembre: "Often when Claude makes the wrong call or isn't looking at the big picture, it's because it doesn't have enough context." MCPs de GitHub, Datadog, Slack, BigQuery.

9. **Optimizar contra una medida.** Agosto: "iterate on X with a profiler and dataset until it hits Y". Octubre: meta medible + forma de medir. Diciembre: "optimize 90th percentile ci time to be <5 mins".

10. **Mantenimiento continuo del código.** Agosto: rutinas de dead code, fuzz, unificar abstracciones. Diciembre: las mismas rutinas semanales.

### Descartados o débiles en Boris

- Rankings de modelos, límites de uso, anuncios de Claude Code, Projects, Tag, auto mode: producto.
- Prompt injection: seguridad de modelos, no un principio de construcción de software para Mario en esta guía.
- "Code is all you need" (septiembre): una línea, sin desarrollo.
- Pedir cosas más grandes cada mes: consejo de ambición ligado a la mejora de modelos, no un invariante de calidad.
- Tech Credit (diciembre): observación de cultura, no principio de construcción.

### Huecos

Boris no tiene julio. Noviembre tiene solo 3 archivos. La evidencia tardía fuerte es el hilo del 23 de diciembre.

## Cuenta 6 — @dexhorthy (363 archivos; julio–diciembre)

Archivos por fecha del nombre: julio (13), agosto (92), septiembre (64), octubre (59), noviembre (62), diciembre (73).

### Candidatos que Dex sostiene

1. **Backpressure: el agente necesita una forma de medir si el trabajo quedó bien.** Julio: "back pressure" (tests, verification, performance testing) separado de "forward pressure". Agosto: black-box tests en SlopCodeBench; "don't turn the lights off". Noviembre: backpressure = linters, tests, ai review, canaries, feature flags. Diciembre: "help agents test their work (browsers, sims, local stacks, ios emulators, etc)"; property tests; "fight slop with deterministic tools".

2. **El humano sigue revisando algo.** Julio: no lee las descripciones de PR, lee el diff. Agosto: "Still read the code, still learning"; "if you're not reading the code, then you can't possibly know how much slop is getting in." Septiembre: "you should read the code"; "there will always be alpha in reviewing *something*". Octubre: "there will always be alpha in reviewing something". Noviembre: "if you don't read the code, please at least read the evals". Diciembre: "Maintain touch with the systems you're building"; "you should maintain system understanding".

3. **Planear lo justo.** Julio: leverage; no gastar 6 horas planeando lo que 10 minutos resuelven. Agosto: "do the right amount of planning to reduce expected pain". Septiembre: planning for leverage vs planning for scope expansion. Diciembre: "plan before you build - 30 minutes up front saves hours during review"; "don't over plan".

4. **Alinear la intención.** Septiembre: mashup de /grill-me y /show-me. Noviembre: "/grill-me is popular because it extracts intent from human to agent" / "/show-me is popular because it extracts intent (or status) from agent to human". Diciembre: modelos que toman todo demasiado literal.

5. **Los guardarraíles de siempre importan más, no menos.** Septiembre: "The same guardrails and bumper lanes we're been building into systems for decades ... are even more important now". Noviembre: linters, tests, previews. Diciembre: "most of what makes a software factory great is technology and ideas that we've had for decades"; lint rules de SlopCodeBench.

6. **La prosa y las specs se desincronizan.** Agosto: "how hard it is to try and keep ALL your specs in sync with ALL your code". Octubre: skills que repiten lo que ya está en los pesos se borran; "ask the model to do something and see if it gets it right". Noviembre: "storing two copies of truth is likely to slow down agents and humans". Diciembre: "every 6 months delete your CLAUDE.md" (citado, con matiz).

7. **Convertir el steering humano en mejora del sistema.** Septiembre: post-mortems semanales para mejorar skills y prompts. Diciembre: "Improving the system over patching the output".

8. **No fiarse de la palabra del modelo.** Agosto: Codex dice que no hizo commit cuando sí, o inventa el siguiente paso. Noviembre: Opus 5.5 parsea una URL con includes. Diciembre: modelos que siguen un patrón después de decir que no lo harán.

9. **Menos trabajo en paralelo, más foco.** Octubre: "Do fewer things in parallel, do them very well". Diciembre: "coding got a lot easier. deciding what to build and how to spend your time is still hard."

10. **Shift left.** Septiembre: "shift collaboration left, shift alignment left". Diciembre: "shift left - find the things that are easy to fix cheaply early on".

11. **Determinismo donde el espacio de estados es grande.** Diciembre: property tests y recorridos deterministas baten enumerar casos; "the more tests you write, the more brittle your software becomes" (citando el episodio). Temprano: backpressure determinista desde julio.

### Descartados o débiles en Dex

- HumanLayer, Factory, RPI/QRSPI, /show-me como producto: herramienta.
- Rankings de SlopCodeBench y de modelos: cambian cada mes; el hallazgo estable es que mantener un código en el tiempo sigue siendo difícil.
- "Software factory": él mismo dice que el término está difundido hasta perder sentido.
- Worktrees, mac minis, SSH: entorno concreto.
- ASD-STE100: palanca de tono, no principio.
- Subagentes: útiles a veces, "playing house" el resto; no es un principio de calidad.

### Huecos

Dex habla mucho de producto y de benchmarks. La evidencia de principios está en posts cortos y en los artículos embebidos.

## Lectura completa

Las seis cuentas están leídas, mes a mes, en este orden: @mattpocockuk, @theo, @Rasmic, @poteto, @bcherny, @dexhorthy. Total de archivos: 412 + 1395 + 163 + 566 + 117 + 363 = 3016.

## Síntesis final

Ocho principios, ordenados por fuerza de evidencia. Cada cita de la página se comprobó contra el `.md`.

1. **Cerrar el ciclo.** Dex jul, Lauren jul–dic, Theo sep, Matt nov, Rasmic dic, Boris dic.
2. **El código es el entorno.** Theo jul y dic, Matt ago, Lauren ago, Boris sep, Dex sep.
3. **La prosa se queda vieja.** Matt ago, Lauren oct y dic, Dex oct y nov, Boris dic.
4. **Alinear antes de construir.** Matt ago y oct, Theo ago, Lauren sep, Boris oct, Dex nov.
5. **El humano se queda con el juicio.** Matt ago, Lauren ago, Dex sep, Boris sep, Rasmic oct, Dex dic.
6. **No creer el «ya está».** Theo ago, Dex ago, Lauren sep, Theo nov, Rasmic dic, Theo dic.
7. **El fallo repetido se vuelve un check.** Theo ago, Lauren ago y nov, Matt sep, Theo oct, Boris dic.
8. **Planear lo justo.** Matt jul, Dex ago, Lauren sep, Boris oct, Dex dic.

Descartados: revisión cruzada entre modelos; no leer el código; la mantenibilidad ya no importa; software factory; ranking de modelos; skills o productos concretos; lenguaje ubicuo (casi solo Matt).

Determinismo se fundió con «el código es el entorno» y «el fallo repetido se vuelve un check»: Matt, Lauren y Dex lo dicen, y ya queda cubierto por esos dos.
