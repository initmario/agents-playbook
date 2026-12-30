# Decisión de ilustraciones

Mario eligió **B, SVG a mano**. Le gustó más el estilo, pero los primeros dibujos no le enseñaron qué cambia al trabajar de otra manera. Ensamblar un ordenador o bajar una sonda no bastaba. La pregunta para cada escena es qué podrá explicar alguien tras diez segundos de juego.

## Ideas antes del dibujo

- **Empieza aquí.** Pedir al agente que repita una condición que se pueda probar evita construir el buscador equivocado. Una terminal recibe «añade un buscador» o «encuentra Café con cafe» y el lector ensaya las mismas búsquedas en ambos casos.
- **Verificar el trabajo.** Un «ya está» no prueba que la nota sobreviva a una recarga. Una sonda pulsa Guardar y recarga la app, así el fallo vuelve al agente para que lo corrija antes de entregar, mientras que sin la prueba lo recibe el lector.

### El taller

- **Copia de trabajo.** Antes de editar, separa una copia del original. Dos documentos y una goma muestran qué contenido se conserva al descartar el intento.
- **Tapachula 3D.** Una foto final no demuestra que la colisión funciona. Un marcador recorre dos caminos hacia la misma plaza y un deslizador revela el primer cruce del muro.
- **Sitio de cliente.** Conservar el borrador permite reintentar sin volver a escribir. El formulario muestra cuántos campos se pierden cuando cortas la conexión.
- **POS.** Perder la respuesta no deshace el cobro. La caja y el proveedor conservan estados distintos y el folio permite consultarlos antes de volver a cobrar.
- **TACSA.** Un saldo final correcto puede ocultar una recepción duplicada. Dos filas de cajas se llenan por suma o por folio según los recibos que introduce el lector.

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

## Guía y biblioteca

- **Portada.** El terminal promete que acabó. Ejecutar una suma en dos versiones permite ver la diferencia entre una respuesta fija y un resultado calculado.
- **Diez prácticas.** El ejemplo del buscador de la primera prueba de «Empieza aquí» representa la reformulación del pedido. El nuevo «Empieza aquí» se ocupa de trabajar en una copia.
- **Principios.** Una brújula de evidencia apunta a citas concretas. Elegir autor y mes evita confundir unos ejemplos con el consenso de todos.
- **Planear.** Una regla delimita qué parte del formulario cambiar. Preguntar por el alcance evita rehacer campos que ya funcionaban.
- **Verificar.** La sonda permite seguir el guardado y la recarga cuadro por cuadro.
- **Reglas.** El sello de una prueba impide que un error de cálculo vuelva a pasar cuando reintroduces el caso que lo causa.
- **Contexto.** En el archivador, una pista obsoleta desvía al agente. Quitarla o consultar un índice comprobado acorta el recorrido.
- **Auditar.** La lupa descubre qué imágenes pierdes al reducir el presupuesto de carga. La segunda métrica protege el contenido.
- **T3 Code.** Un paquete viaja a otra máquina. Confirmar la versión revela si se ejecutó el código que se quería probar.
- **Automatizar.** Un interruptor detiene la cinta del bot. Distinguir eventos por su identificador evita ejecutar la misma tarea dos veces.
- **Diseño.** Un prototipo enseña cómo se conserva el formulario tras un fallo. El segundo intento muestra cuántos campos hay que repetir.
- **Entorno.** Los cartuchos de versión, comando y resultado permiten repetir una prueba sin depender del chat original.
- **Conexiones.** Una cadena de tres eslabones vincula la prueba con su resultado y con la siguiente sesión. El orden decide si el relevo puede usarlo.
- **Mesa de revisión.** Una caja de pruebas compara un valor escrito a mano con la salida de la función real ante una avería.
- **Línea de tiempo.** La cinta de meses contrasta recomendaciones fechadas y muestra cuándo falta evidencia.
- **Choques.** Dos vagones se cruzan. Decidir según las consecuencias del cambio evita tratar un envío real como si fuera una vista previa.
- **Plan.** Un calendario de cuatro entregas distingue leer de demostrar. Cada corte trae una variación para intentar romper la prueba.
