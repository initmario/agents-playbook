# Día 19 — Convierte un bug pasado en un check

Tiempo: 30-45 min.

Se apoya en: El día 5 pidió no repetir la corrección. Hoy eso se vuelve un check.

## La práctica

Un check de CI corre solo. Boris pide mirar bugs pasados y agregar la revisión que los habría frenado. Hoy haz uno, no el 90%. El 90% es la meta del prompt, no la de estos 45 minutos. (interpretación)

## Copia esto

```text
Look at every past bug and regression, and implement the ci checks that would have prevented them. Prefer simple checks like using types and lint rules where possible. Make sure your fixes are robust and won’t quickly regress as the codebase evolves. Hill climb until you find the guardrails that would have prevented 90% of past breakages.
```

## Dónde aplicarlo

Elige un bug que ya te pasó en el juego o en un cliente. Si no hay CI, corre el check en tu máquina y anótalo.

## Cómo sabes que funcionó

Reintrodujiste el bug a propósito en una copia y el check falló. Luego lo quitaste.

## Fuentes

- Post: https://x.com/bcherny/status/2136639215517786301
- Archivo: `posts/bcherny/2026-12-25-2136639215517786301.md`

## Semilla para X

**Gancho:** Tomé un bug que ya me había pasado y le puse un check.

**Qué intenté:** Usé el prompt de Boris y me quedé con un solo check que sí pude probar.

**Qué contar:** El check sirve si falla cuando el bug vuelve.

**Tu resultado:** [TU RESULTADO: captura / número / error]

**Crédito:** https://x.com/bcherny/status/2136639215517786301

Esto es una semilla, no el post final.
