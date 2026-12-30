# Día 17 — Pide casos límite

30-45 min · Práctica (interpretación)

Prueba en un entorno ficticio. Imagina que el proveedor aceptó el cobro y la caja se reinició antes de recibir respuesta.

## Pedido para el chat

Solo lectura. Ordena por impacto el doble toque y el reinicio. Para el peor caso identifica qué estado persistente inspeccionarías y qué resultado sería incorrecto. Usa datos ficticios. No publiques ni uses servicios externos.

## Cómo sabes que funcionó

Simula el peor caso y cuenta efectos por folio. Un cargo duplicado o un estado desconocido sin resolver bloquean la entrega.

## Originales de referencia

```text
Have Claude check for edge cases: “use a workflow + my verify.md to check for edge cases”
```

## Fuentes

- Post: https://x.com/bcherny/status/2135853371508814317
- Archivo: `posts/bcherny/2026-12-23-2135821781680509089.md`
- Post: https://x.com/dexhorthy/status/2131513305072341432
- Archivo: `posts/dexhorthy/2026-12-11-2131513305072341432.md`

## Nota opcional para X

Un caso límite encontrado hoy es más barato que un bug del cliente mañana. Cuenta con tus palabras qué intentaste y qué pasó. Acredita las fuentes de arriba y omite datos privados.

<!-- ilustracion: Pide casos límite. Sin la práctica, un reinicio duplica el cargo. Con ella, el folio permite conciliar. Interacción sugerida, alterna ambos casos y predice el resultado antes de revelarlo. -->
