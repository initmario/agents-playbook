# Día 04 — Deja que pruebe la app de verdad

30-45 min · Práctica (interpretación)

En otro hilo usa la ruta de ayer. En Claude Code puedes usar verify si ya está disponible.

## Pedido para el chat

Solo lectura. Con los pasos que te compartí, identifica una acción visible y un control que deba fallar. Dime qué observar en ambos. Usa datos ficticios. No publiques ni uses servicios externos.

## Cómo sabes que funcionó

Corre la acción localmente. Repite con una entrada incorrecta y confirma que falla por la causa esperada.

## Originales de referencia

```text
The best way to do this is to create a skill called "verify" with instructions. Put the skill in the relevant .claude/skills/ folder. You can have as many of these as you want in your codebase, and they can even nest. Claude will know to reach for the right one.
```

## Fuentes

- Post: https://x.com/bcherny/status/2135821789733499201
- Archivo: `posts/bcherny/2026-12-23-2135821781680509089.md`

## Nota opcional para X

Probar de punta a punta es abrir la app y recorrer el flujo, no solo correr un test inventado. Cuenta con tus palabras qué intentaste y qué pasó. Acredita las fuentes de arriba y omite datos privados.

<!-- ilustracion: Deja que pruebe la app de verdad. Sin la práctica, se confunde arranque con prueba. Con ella, se observa una acción. Interacción sugerida, alterna ambos casos y predice el resultado antes de revelarlo. -->
