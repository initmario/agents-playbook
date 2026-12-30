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

## Retos de las tarjetas

Estas escenas comparten piezas como los folios, el reloj y la caja, y cambian el recorrido según la decisión. Las preguntas con opciones de la guía conservan sus botones y su razonamiento. Los ejemplos añadidos son simulaciones locales con cifras ficticias.

### Principios

1. **Ciclo.** Una pantalla que promete éxito y un disco que se vacía al recargar separan decir de demostrar.
2. **Entorno.** Una puerta frente a la caja impide que entre una cantidad negativa.
3. **Prosa.** Una carpeta cambia de lugar y una flecha señala cuándo deja de servir el mapa.
4. **Alinear.** La instrucción llega al sobre de salida o se detiene en borradores según el límite que el agente repite.
5. **Juicio.** Una llave de revisión deja en espera el dinero que se iba a transferir.
6. **Palabra.** Un mapa del recorrido delata el obstáculo atravesado que la foto de llegada oculta.
7. **Prueba.** Un billete duplicado se frena al repetir un caso conocido.
8. **Plan.** Un reloj asigna más revisión al envío irreversible que al ajuste de una copia.

### Mesa, conexiones y choques

- El cruce entre una paleta y un buzón separa lo que se descarta de lo que sale al público.
- Una calculadora con la cuenta vacía delata el total escrito a mano.
- Un fotograma fechado revela si se vio el mismo cambio que se va a aprobar.
- Dos filas de cajas obedecen a las recepciones del ejercicio para comparar tope y folio.
- Un micrófono pierde el «no» al dictar y la lectura de vuelta lo recupera.
- Una avería provocada separa el test que siempre pasa de la alarma que funciona.
- La ruta del mapa se entrega en otra sesión para que encuentre el alta.
- El contador de cuadros descubre la reserva de memoria que se repite en cada uno.
- Una cinta de eventos con memoria conserva solo un trabajo por aviso.
- Dos sondas miden entrada y salida para encontrar la primera desviación.
- Una regla se ensaya con un expediente nuevo para decidir si merece conservarse.
- Un proveedor falso cuenta cuántos cargos pasaron desapercibidos en la revisión.
- Una línea en el editor y una carta en el buzón muestran que importa el efecto del cambio.
- Dos recibos revelan si la propina se calcula en un lugar o en dos.
- Una devolución parcial exige conservar el folio además del saldo.
- Un reloj de una hora se agota con cada interrupción.
- Una visita al formulario permite añadir el caso real que faltaba en la prueba.

### Herramientas y meses

- Dos carpetas de proyecto distinguen el hilo correcto antes de editar.
- Una etiqueta de versión en el disco permite recuperar el punto de partida.
- Una ficha con comando y resultado da al relevo una prueba repetible.
- Un cajón de archivos incluye la pieza nueva que la comparación omitía.
- Una caja de herramientas se llena según el fallo observado.
- Una lupa sigue un cobro más allá de la opinión del revisor.
- Una tijera recorta el manual y un segundo recorrido comprueba si se perdió una instrucción.
- Un cronómetro compara dos esfuerzos sobre el mismo caso.

### Entregas y días

- **Días 7, 14, 21 y 30.** El mapa acelera el movimiento, la pantalla recibe un nombre largo, la caja se reinicia y el almacén recibe otro folio. Cada entrega enfrenta el caso original a esa variación.
- **01.** Un micrófono y un sobre muestran lo que pasa si el agente no repite una prohibición.
- **02.** El reloj registra el primer intento para comprobar si el siguiente mejoró.
- **03.** El enchufe que falta en la consola revela qué dependencia impide probar.
- **04.** Una pantalla encendida no garantiza que el mando mueva al personaje.
- **05.** Un molde defectuoso sigue reproduciendo el error hasta corregir la plantilla.
- **06.** Una línea de código abre el buzón y obliga a revisar la consecuencia antes de actuar.
- **07.** Un segundo mando repite el fallo solo si conserva la ruta.
- **08.** Un reloj limita el esfuerzo antes de que se consuma la tarde.
- **09.** La cinta del bot puede lanzar una sola tarea de diagnóstico o repetir una sospecha.
- **10.** Una ficha de diseño guarda el motivo cuando se cierra la conversación.
- **11.** El inventario apunta al manual sin editarlo cuando se respeta la lectura.
- **12.** Una regla sobre la pantalla señala cuál de dos tamaños cumple el mínimo.
- **13.** Una prensa comprime el historial y puede perder la prohibición de publicar.
- **14.** Otro hilo abre la carpeta al día siguiente y busca la decisión que falta.
- **15.** Un mapa deja ver el salto de pared que oculta la meta.
- **16.** El sello de fecha del video se coteja con la versión en revisión.
- **17.** La caja consulta el folio después del reinicio para evitar un cobro doble.
- **18.** Una flecha del mapa se comprueba siguiendo la ruta en la aplicación.
- **19.** Una alarma cambia al reintroducir el error y al repararlo.
- **20.** Dos notas junto al cobro distinguen repetir el código de explicar el motivo.
- **21.** La barrera de publicación aplica la regla incluso con la conversación cerrada.
- **22.** La antena del bot y la consola local aclaran quién recibe el encargo.
- **23.** Una cola con un solo permiso impide que una investigación quede encendida.
- **24.** Una puerta con seis condiciones deja un proceso sin límites en espera.
- **25.** Dos sobres con el mismo identificador entran en la cola y se cuentan las salidas.
- **26.** El reloj y el contador de errores permiten verificar dos metas a la vez.
- **27.** Un formulario cortado por la red permite medir el coste de un reintento.
- **28.** Un mapa con una pista menos deja ver dónde se atasca el relevo.
- **29.** Dos cajas con folios distintos protegen el caso anterior al corregir el nuevo.
- **30.** Una lista se enfrenta a un ejemplo reservado para decidir si ahorra pasos.
- **Lector.** Un carril de mensajes permite saltar del inicio del hilo a la respuesta citada por su ID y comparar el texto de ambos.

### Casos adicionales del taller integrado

- El ticket del mesero aclara si la corrección afecta al texto o al dinero.
- La terminal de cobro distingue una sola pantalla de dos cargos reales.
- Una plantilla y una barrera muestran qué pasa al copiar un ejemplo obsoleto.
- Una caja recibida queda fuera del estante disponible hasta que alguien la revisa.
- El reloj de quince minutos detiene el diagnóstico antes de gastar la cuota.
- La compuerta del bot retiene una orden de publicar que llegó como dato.
- El teclado de un cliente revela si se perdió el nombre al corregir el formulario.

## Resultado y comprobaciones

El primer A/B quedó documentado antes del rebase. Los intervalos entre commits de autor dan una aproximación al tiempo de cada prototipo. Para «Empieza aquí» fueron 1 min 51 s para A y 1 min 51 s para B. Para «Verificar» fueron 7 min 23 s para A y 1 min 44 s para B, con 6 min 07 s aparte para integrar y publicar la primera comparación. Incluyen el trabajo que coincidió con esos intervalos. No son mediciones de ejecución ni de tiempo de dibujo puro.

- A da más detalle al mecanismo y necesita más piezas para representarlo.
- B deja más sitio para leer el fallo en una pantalla pequeña.
- En ambos faltaba una consecuencia visible. Mario eligió B y pidió poder provocar el fallo, ver a quién llega y repetir la prueba.

La portada muestra una suma fija que pasa el primer caso, falla el segundo y se puede comparar con la función corregida. El taller usa una copia y cuatro casos concretos. El buscador de la comparación quedó en «Diez prácticas para consultar». El relevo está representado por fichas de dominó. El formulario de diseño enseña los campos que se pierden al fallar el envío.

Los 98 comentarios de ilustración de la edición nueva se cubren con 62 escenas en la guía, 5 en el plan, una en cada lección y una en el lector. Las cuatro entregas se pueden repetir en la lección correspondiente. Son 102 apariciones. Las decisiones breves combinan piezas SVG compartidas, dos caminos y un paso de predicción. Los simuladores largos mantienen su propio estado. Los controles del almacén y las preguntas de la guía son los que mueven esas figuras. Ningún juego cambia el avance de la bitácora.

Los SVG usan el color del texto y variables de tema. El ajuste de sistema es el inicial. Las animaciones se omiten al pedir movimiento reducido. No se ejecutan Anatomy, WebGL ni shaders en la página. Se sirve directamente desde la raíz, sin instalar dependencias para visitar el sitio.

### Verificación

- Regenerar con `python3 build_site.py` y `python3 build_plan.py`. Revisar rutas, citas, figuras y tema con `python3 verify_site.py`.
- Comparé las 33 páginas con la versión integrada del taller en `79a78aa`. Se conservaron el texto editorial, 994 enlaces, 194 botones de copia y 233 bloques preformateados. Las frases nuevas pertenecen a las ilustraciones.
- En Chromium comprobé las dos rutas de los retos de los 30 días, las 174 fuentes y las 53 respuestas que permiten saltar entre el inicio y un mensaje posterior. Probé los 21 simuladores de la guía con ambas estrategias y los extremos de sus controles. Verifiqué el índice con teclado y la persistencia de tema, proyecto y bitácora al recargar en un perfil de prueba.
- Capturas de escritorio a 1440 px y de móvil a 390 px con tema claro y oscuro. Revisé además 320 y 768 px, el movimiento reducido y un recorrido con animación. La portada con sus hojas de estilo y scripts ronda los 105 kB comprimidos con gzip en local.
- La meta de comprensión en diez segundos orientó el diseño. No se realizó una prueba cronometrada con lectores nuevos.
