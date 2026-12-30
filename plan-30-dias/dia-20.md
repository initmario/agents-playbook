# Día 20 — Borra comentarios que solo repiten el código

Tiempo: 30-45 min.

Se apoya en: Menos texto muerto deja más espacio para las decisiones que sí importan.

## La práctica

Matt pide clasificar comentarios. Tautología es un comentario que solo repite lo que el código ya dice. Hoy hazlo en un solo archivo o una carpeta chica.

## Copia esto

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

## Dónde aplicarlo

Una carpeta del juego o del sitio de cliente. Cambia `<my codebase | this section of the code>` por esa ruta. El resto del prompt se queda igual.

## Cómo sabes que funcionó

Tienes la lista clasificada. Borraste al menos un comentario que solo repetía el código, o anotaste que no había ninguno.

## Fuentes

- Post: https://x.com/mattpocockuk/status/2123798388227403983
- Archivo: `posts/mattpocockuk/2026-11-20-2123798388227403983.md`

## Semilla para X

**Gancho:** Revisé comentarios de una carpeta y separé los que solo repetían el código.

**Qué intenté:** Pegué el prompt de Matt sobre una sola sección.

**Qué contar:** Una decisión que no es obvia se queda. Un comentario que repite el código, no.

**Tu resultado:** [TU RESULTADO: captura / número / error]

**Crédito:** https://x.com/mattpocockuk/status/2123798388227403983

Esto es una semilla, no el post final.
