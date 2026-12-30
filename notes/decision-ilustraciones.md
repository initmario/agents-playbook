# Decisión de ilustraciones

Elegí **B, SVG dibujado a mano**, para la guía. Comparé dos conceptos en la misma página, con el mismo tamaño, color y controles, a 1440 y 390 px, en claro y oscuro. Es una decisión de diseño basada en inspección visual y tamaño de archivos. No se midieron preferencias de lectores.

- En «Empieza aquí», la cinta de Anatomy transmite el avance, pero exige interpretar los símbolos. En el despiece, las etiquetas vinculan planear, actuar y verificar con tres piezas que se pueden ensamblar. Las tres etapas se leen incluso en reposo.
- En «Verificar el trabajo», el banco de Anatomy explica muy bien el contacto de la sonda. En la versión manual se distinguen la skill, la app y el comprobante a escala de teléfono. Al pulsar, la ventana desciende y la captura recibe el visto bueno.
- El despiece permite jugar a montar y desmontar el objeto. Mantiene las pistas visuales cuando el lector prefiere reducir el movimiento.

## Coste de los prototipos

Medí los bytes UTF-8 de cada elemento SVG completo del ensayo y comprimí cada uno por separado con gzip. El HTML, el CSS y el controlador compartido quedan fuera de esta comparación.

| Tema | Variante | Bytes SVG | Bytes gzip | Elementos SVG |
| --- | --- | ---: | ---: | ---: |
| Empieza aquí | A · Anatomy | 129 161 | 21 078 | 747 |
| Empieza aquí | B · A mano | 6 464 | 2 168 | 104 |
| Verificar | A · Anatomy | 117 770 | 20 730 | 600 |
| Verificar | B · A mano | 4 946 | 1 660 | 83 |

Los dos SVG manuales suman 187 elementos y 3 828 bytes comprimidos. Es una ventaja al repetir el patrón en una guía larga. El tamaño del archivo por sí solo no mide la velocidad de carga.

La prueba está en el commit `224219f` de la rama de diseño. Requiere la skill Anatomy fijada en el archivo de bloqueo de ese commit para regenerarse con `node compare/build.mjs --audit`. La guía publicada funciona con archivos estáticos.
