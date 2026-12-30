# Día 20 — Distingue comentarios útiles de repeticiones

30-45 min · Práctica (interpretación)

Un comentario puede repetir lo obvio o explicar una decisión difícil de cambiar.

## Pedido para el chat

Solo lectura. Clasifica los comentarios de un solo archivo. Señala uno redundante y otro que explique una decisión, si existen. Propón el cambio en texto. No abras incidencias ni cambies reglas. Usa datos ficticios. No publiques ni uses servicios externos.

## Cómo sabes que funcionó

Decide qué explicación conservar. Si quitas una repetición en tu copia, revisa que solo cambió esa línea.

## Originales de referencia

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

## Fuentes

- Post: https://x.com/mattpocockuk/status/2123798388227403983
- Archivo: `posts/mattpocockuk/2026-11-20-2123798388227403983.md`

## Nota opcional para X

Una decisión que no es obvia se queda. Un comentario que repite el código, no. Cuenta con tus palabras qué intentaste y qué pasó. Acredita las fuentes de arriba y omite datos privados.

<!-- ilustracion: Distingue comentarios útiles de repeticiones. Sin la práctica, se borra el motivo. Con ella, se conserva la decisión. Interacción sugerida, alterna ambos casos y predice el resultado antes de revelarlo. -->
