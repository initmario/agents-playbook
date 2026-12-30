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

## Siguiente

Cuenta 2: @theo, julio → diciembre.
