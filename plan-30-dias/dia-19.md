# Día 19 — Convierte un bug pasado en un check

30-45 min · Práctica (interpretación)

La integración continua (CI) ejecuta comprobaciones automáticas. El objetivo del post es ambicioso. Boris reportó alrededor de 30 a 40 % en su caso. Aquí basta una regresión.

## Pedido para el chat

Solo en local. En la copia desechable, reproduce solo el fallo que te describí. Añade una prueba que falle por esa causa, aplica el arreglo mínimo y repite. Muestra ambas salidas y el diff. Detente si no logras reproducirlo. Usa datos ficticios. No publiques ni uses servicios externos.

## Cómo sabes que funcionó

Desactiva solo el arreglo en la copia. La prueba debe fallar otra vez. Restáuralo y confirma que también pasa el control válido.

## Originales de referencia

```text
Look at every past bug and regression, and implement the ci checks that would have prevented them. Prefer simple checks like using types and lint rules where possible. Make sure your fixes are robust and won’t quickly regress as the codebase evolves. Hill climb until you find the guardrails that would have prevented 90% of past breakages.
```

## Fuentes

- Post: https://x.com/bcherny/status/2136639215517786301
- Archivo: `posts/bcherny/2026-12-25-2136639215517786301.md`
- Post: https://x.com/poteto/status/2130046873268334977
- Archivo: `posts/poteto/2026-12-07-2130046873268334977.md`

## Nota opcional para X

El check sirve si falla cuando el bug vuelve. Cuenta con tus palabras qué intentaste y qué pasó. Acredita las fuentes de arriba y omite datos privados.

<!-- ilustracion: Convierte un bug pasado en un check. Sin la práctica, el fallo se escapa. Con ella, el control falla y vuelve a pasar. Interacción sugerida, alterna ambos casos y predice el resultado antes de revelarlo. -->
