# De la plaza de Tapachula al cierre de caja

## Los 10 cambios que haría primero (interpretación)

| Orden | Cambio y lugar | Cómo se gana | Dominio · diversión · práctica |
|---|---|---|---|
| 1 | Reemplazar el arranque por **La esquina imposible**. Juntar D01, 02, 04 y la mejor parte del 19. | En la primera sesión Mario reproduce un fallo, ve su arreglo y demuestra que su prueba se pone roja si regresa. | Alta · alta · alta |
| 2 | Convertir los 30 días en cuatro entregas con **un requisito sorpresa** cada una. | El segundo cambio conserva el primero. Alguien más puede usar el resultado sin ayuda. | Alta · alta · alta |
| 3 | Añadir **Caja cerrada** y **La entrega fantasma**. Hoy faltan el POS y TACSA. | Mario detecta un cobro duplicado y un reintento de recepción con saldo aparentemente correcto. | Alta · alta · alta |
| 4 | Hacer que Mario juegue de **revisor** antes de ver el veredicto del agente. | Descubre un diff equivocado, una captura engañosa o una prueba que nunca falla. | Alta · alta · alta |
| 5 | Separar la cita del pedido ejecutable. Corregir primero D09, 11, 19, 20, 23 y 26. | Lo copiado respeta alcance, tiempo, permisos y condición de paro. | Alta · media · alta |
| 6 | Cambiar **Para tu stack** por una ruta local que sí incluya Grok Build, Codex y Claude Code en T3. | Una segunda sesión ejecuta la misma comprobación desde cero. Grok Bot queda opcional. | Alta · media · alta |
| 7 | Transformar **Choques** en decisiones con consecuencia y revancha. | La elección cambia al revelar que un ajuste de una línea manda un correo o afecta dinero. | Alta · alta · media |
| 8 | Darle a **Diseño** una prueba con una persona y a **Auditar** un presupuesto y una métrica que proteger. | Mario descarta una variante bonita o veloz que impide terminar una tarea. | Alta · alta · alta |
| 9 | Guardar evidencia y el siguiente paso. Reducir a una sola lista el plan y volver opcional la semilla para X. | Al volver tras exámenes aparece la prueba pendiente, aun sin racha. | Media · alta · alta |
| 10 | Reparar siete enlaces, fechar los consejos y abrir cada celda de evidencia. | Mario puede ir de una regla al mensaje exacto y su mejor objeción. | Alta · media · media |

**Criterio de orden (interpretación).** Primero lo que cambia la siguiente hora de trabajo y se transfiere a varios repos. Desempato por dependencia y costo de equivocarse. Las valoraciones son expectativas de diseño. Haría las correcciones de texto y fuentes de 5 y 10 en la primera entrega editorial, sin esperar el desarrollo de los juegos.

**Mi apuesta (interpretación).** En la guía conté 160 botones para copiar. En las 30 lecciones, otros 37. Ninguna página diaria enlaza a la siguiente. Si Mario hace una sola cosa hoy, que sea **reintroducir un error en una copia para poner a prueba al verificador**. Si la prueba sigue verde, acaba de descubrir algo que ni una captura ni una calificación perfecta le habrían dicho.

[Probar una sesión](#primera) · [Rutas y niveles](#rutas) · [Resolver choques](#choques) · [Conexiones](#puentes) · [Auditoría de la guía](#guia) · [30 días](#dias) · [Fe de erratas](#fuentes) · [Implementación](#producto) · [Cobertura](#metodo)

**Convención.** Cada marca **(interpretación)** cubre todas las propuestas, ejemplos, juicios y síntesis del bloque o tabla que encabeza. Las comillas angulares encierran fragmentos literales del cuerpo indicado, en su idioma y con su ortografía. Los enlaces de autor sin cita documentan la idea resumida. Las instrucciones en español son mías. Los casos son retos propuestos en copias locales con datos ficticios. No he inspeccionado los repos de los clientes, su esquema, el motor del juego ni sus políticas.

<a id="primera"></a>
## Juega una sesión hoy (interpretación)

**La esquina imposible · 45 minutos · un solo hilo en T3 Code.** Escoge una esquina real del mapa. Si el juego aún no arranca, usa un formulario local del sitio y sustituye el recorrido por enviar dos veces con doble clic. Si solo tienes 15 minutos, para al guardar una reproducción. Ese avance sirve mañana.

1. **0–5 min.** Abre una rama de prueba desde un estado conocido. Identifica el commit, archivos previamente modificados y la forma documentada de arrancar. Guarda el punto de partida. Evita mezclar trabajo ajeno. Elige el agente que ya funciona. Sin instalar nada.
2. **5–15 min.** Intenta rozar la pared y doblar hacia la plaza. Anota posición o referencia visual inicial, cámara, teclas, orden y duración. Graba el intento y uno que sí funcione. Antes de preguntar, apuesta si falla la colisión, la cámara o el control. Si no falla, declara el caso como control y ensaya otra entrada. Nunca fabriques un bug del producto.
3. **15–25 min.** Mario localiza el archivo que transforma entrada en movimiento. Predice qué valor dejaría de cambiar al atorarse. Pide al agente una lectura, compara con el código y ejecuta tú la prueba desde terminal. Si aún no hay automatización, acepta una ruta manual repetible como primera vuelta.
4. **25–38 min.** Autoriza un cambio mínimo local. Corre la misma ruta y la de control. Guarda el diff, los pasos y la evidencia antes y después. Si no hay arreglo, guarda el primer punto de divergencia. Si no hay fallo real, en una copia desechable introduce una pausa artificial solo en esa esquina y comprueba que la detectas.
5. **38–45 min.** Sin cambiar la prueba, desactiva únicamente el arreglo en la copia. Debe fallar **por la causa esperada**. Restáuralo y repite. Una app que ya no arranca no demuestra que tu prueba detecta colisiones. Cierra el chat y explica en voz alta qué faltaría para confiar en el cambio.

**Primer pedido para copiar (interpretación)**

```text
Trabaja en modo lectura. Quiero llegar a la plaza desde [punto] pasando junto a [pared].
Con [entradas] observo [síntoma]. Debería [resultado].
Repite el problema, señala una duda que cambie la solución y rastrea una entrada
hasta el movimiento en archivos reales. Dime cómo correrlo y qué observar.
Sin editar, instalar, publicar ni usar datos externos. Detente tras el diagnóstico.
```

**Segundo pedido, después de aceptar el diagnóstico (interpretación)**

```text
En esta rama de prueba, corrige solo [causa comprobada]. Tienes dos intentos.
Conserva [ruta de control]. Ejecuta ambas rutas desde el mismo estado.
Devuelve comando o pasos, versión, resultado observado y diff. Si no puedes
reproducirlo, para y dime qué dato falta. Nada de PR, merge ni despliegue.
```

<details>
<summary>Ronda de prueba. El video termina en la plaza. ¿Ya quedó? Decide antes de abrir.</summary>

**Giro (interpretación).** Una corrección teletransporta al jugador al destino después de dos segundos. La captura final y una prueba que solo lee la posición final pasan. Busca el primer cuadro donde atraviesa la pared. Verifica dos propiedades, que nunca invada el obstáculo y que pueda avanzar por el costado libre. Quedarse inmóvil satisface la primera. Teletransportarse puede satisfacer la segunda. Si el motor salta entre cuadros, revisa también el trayecto entre posiciones consecutivas. Guarda la ruta como caso de regresión.

**Revancha.** Repite desde el otro lado y cambia la frecuencia de actualización. Si el recorrido no es determinista, conserva entradas con sus tiempos y varios intentos. No prometas repetición exacta por guardar solo una semilla.

</details>

**Por qué esta misión (interpretación).** [Rasmic 11 dic](https://x.com/Rasmic/status/2131520704545968635) propone conducir por Toronto en un solo pedido, pero el mismo Rasmic advierte «3D is not a good judge of coding ability» [Rasmic 12 oct](https://x.com/Rasmic/status/2109796737103569001). Para el trabajo de ingeniería usaría la simulación reproducible de [Lauren 1 nov](https://x.com/poteto/status/2117043478140276847), la hoja de 12 capturas de [Matt 13 sep](https://x.com/mattpocockuk/status/2099172859599880503) y la reducción de fallos de [Dex 11 dic](https://x.com/dexhorthy/status/2131513305072341432). La parte divertida es jugar y encontrar el atajo tramposo. Lauren cuenta «80% of my time was spent playtesting the game» [Lauren 1 nov](https://x.com/poteto/status/2117064701532389629). Es su experiencia.

<a id="rutas"></a>
## De principiante a poder soltarle trabajo de verdad (interpretación)

La escalera parte de [Matt 9 sep](https://x.com/mattpocockuk/status/2097611379763007870), que ordena lectura de código, terminal, tipos y pruebas, estructura y lenguaje compartido. Lauren recomienda «one new concept at a time that is slightly harder than what you already know» [Lauren 26 ago](https://x.com/poteto/status/2092648796224475243). Matt propone dar responsabilidad real con consecuencias acotadas [Matt 4 sep](https://x.com/mattpocockuk/status/2095902639158440210). Por eso cada nivel exige hacer algo sin que el agente dé la respuesta primero.

| Nivel | Pregunta para entrar directo | Para pasar sin ayuda | Si te atoras |
|---|---|---|---|
| 0 · Explorador | ¿Cómo corre esto? | Arrancas el proyecto, señalas entrada, función y salida, interpretas un error y encuentras el diff. | Pide una sola pista con archivo y función. Explica qué hace una línea antes de seguir. |
| 1 · Cazabugs | ¿Puedes hacerlo fallar otra vez? | Reproduces, arreglas y vuelves a romper en copia. Otra sesión reproduce el resultado. | Reduce a un dato, una acción y una observación. |
| 2 · Diseñador de pruebas | ¿Qué salida incorrecta todavía pasaría? | Inventas el caso que engaña al verificador, mejoras la prueba y proteges el caso válido. | Enseña al agente dos resultados y pídele que encuentre qué dato los distingue. |
| 3 · Responsable de producto | ¿Qué le cuesta a otra persona? | Observas a alguien usarlo, cambias una decisión y conservas lo que ya servía. | Pide una tarea concreta y observa en silencio. Anota el primer tropiezo. |
| 4 · Responsable del sistema | ¿Qué pasa si llega tarde, dos veces o a medias? | Modelas un estado imposible, reproduces la secuencia, corriges el límite del módulo y ensayas cómo volver atrás. | Dibuja tres estados y una transición prohibida. |
| 5 · Hardcore | ¿Qué le puedes delegar mañana? | Mides un flujo en una tarea nueva, detectas una regresión sembrada, limitas permisos y costo, y demuestras cuándo apagarlo. | Regresa a modo observación. Investiga la primera decisión donde humano y agente difieren. |

### Cuatro semanas con entregas, aunque cambie la carga de la escuela

| Semana | Entrega de 10 h, incluidos los ejercicios | Si tienes hasta 20 h, elige una ampliación | Giro que se revela al final |
|---|---|---|---|
| 1 · Tapachula | 2 h arrancar y leer, 3 h reproducir, 3 h arreglar, 2 h repetición y demo. | Automatiza el recorrido y compara dos ajustes de cámara sin etiquetas. | Se juega en otra máquina o a otra frecuencia. |
| 2 · Sitio | 2 h objetivo y referencias, 3 h variantes, 3 h implementar, 2 h observar y corregir. | Prueba con red lenta y una segunda persona. Mide costo de cargar imágenes. | Llega un nombre largo y falla la primera petición. |
| 3 · POS | 2 h acordar regla, 3 h simulador, 3 h prueba de integración local, 2 h revisión y vuelta atrás. | Ejecuta dos solicitudes simultáneas contra almacenamiento local y revisa el registro de operaciones. | El servidor sí aceptó el pago, la respuesta se perdió. |
| 4 · TACSA | 2 h vocabulario y ejemplos, 3 h importador en seco, 3 h fallos y recuperación, 2 h relevo. | Agrega un modo de observación y una evaluación a ciegas con casos reservados. | Llega una corrección con el mismo identificador y otra cantidad. |

**Cómo reutilizar el plan sin hacer 30 sesiones por obligación.** En orden de valor dentro de cada entrega, el primer grupo es la ruta corta y el segundo se abre si sobra tiempo o aparece el obstáculo.

| Entrega | Imprescindible | Profundizar o desbloquear |
|---|---|---|
| Juego | 01 + 02 + 04 + 19, luego 07 con otra ruta | 03 si falta control, 05 si se repite, 08 y 15 integrados al pedido |
| Sitio | 27 + 16 + 26 + 28 con una persona | 06 para elegir estrategia, 09 para mejorar el encargo, 12 para resolver un desacuerdo visual |
| POS | 17 + 18 + 21 con un reintento | 10 y 14 para relevo, 11 y 20 si las instrucciones o comentarios engañaron al agente |
| TACSA | 24 + 25 en simulación, 29 + 30 con evidencia | 13 solo si se pierde contexto, 22 y 23 solo si delegar resuelve una necesidad concreta |

Los días actuales suman **14 h 20 min a 21 h 30 min** en el mes, contando 26 sesiones de 30–45 min y cuatro de 20–30. Úsalos dentro de esas horas de proyecto. Si solo tienes un repo disponible, juega las cuatro semanas ahí, pasando de reproducir a validar con alguien, resistir duplicados y delegar. El calendario es flexible. Los criterios para pasar se conservan.

### Secciones nuevas que sí abriría entre clases (interpretación)

#### A. Dos diseños y un cliente con prisa · 90 min

**Aprendes** a separar gusto de éxito de la tarea. [Rasmic 6 dic](https://x.com/Rasmic/status/2129614689327816756) parte de referencias y sistema visual. [Theo 6 oct](https://x.com/theo/status/2107615261893464226) muestra varias maquetas y [Matt 21 oct](https://x.com/mattpocockuk/status/2112880319934165307) pide al menos una persona que realmente use lo construido.

**Juega.** Elige una acción real de un sitio, por ejemplo pedir una cotización. Construye dos variantes locales con la misma información y tipografía. Cambia solo la ubicación de la acción. Vota a ciegas, oculta el nombre del modelo y pide a alguien que inicie una cotización desde su celular sin decirle dónde tocar. Usa un destino simulado. Registra primer clic, si acabó y qué pasó al fallar la red. Un intento con una persona aporta una pista, no una tasa de conversión.

**Entregas** una variante, tres estados visibles (enviando, error recuperable, confirmado) y un antes/después. Pierde si borra el texto al fallar o confirma un envío inexistente. Bonificación si cambiaste tu voto al ver a la persona. Si nadie puede hoy, deja pendiente la validación humana. No la suplas con el voto de otro modelo.

#### B. Caja cerrada · 2 h para la primera ronda

**Aprendes** a razonar sobre efectos persistentes. [Lauren 8 nov](https://x.com/poteto/status/2119521036660314339) propone dibujar flujos, [Boris 23 sep](https://x.com/bcherny/status/2102898067133595992) trata el contraejemplo como sospecha que se reproduce, [Dex 11 dic](https://x.com/dexhorthy/status/2131513305072341432) propone propiedades que deben cumplirse siempre. Una pantalla con un ticket no dice cuántas veces se cobró.

**Reglas de juguete.** Cuenta de 180 pesos, una sola operación A por el total, proveedor falso que permite consultar el resultado por A. Sin propinas ni pagos parciales en esta primera vuelta. Antes de pedir código, dibuja abierta → pendiente → pagada. Distingue rechazo confirmado de resultado desconocido. Conserva identidad de operación y registro de efectos. Ninguna llamada a una pasarela real.

| Carta | Qué simula el proveedor | Qué debe ver Mario |
|---|---|---|
| Doble toque | Recibe A dos veces | Un efecto por 18,000 centavos. Una cuenta pagada. |
| Sin señal | Registra A y pierde la respuesta | Pendiente hasta conciliar. El reintento de A no cobra otra vez. |
| Reinicio | Se borra el estado en memoria entre intentos | La misma respuesta final al consultar A. Verifica el registro persistente. |
| Rechazo | Confirma que A no se aplicó | Cero cobros. La cuenta puede volver a abierta. |
| Cambio de importe | Reaparece A por 190 pesos | Conflicto visible, sin sobrescribir el cobro previo. |

**Giro.** El agente deshabilitó el botón y pasó el video. Reinicia la app entre la aceptación y la respuesta. ¿Se conserva el identificador? Si solo se deduplica en la interfaz, manda dos solicitudes desde el simulador. Ganas al exhibir la secuencia más corta que rompe la primera solución, corregirla y distinguir conteo de solicitudes de conteo de efectos. Para subir, cambia el contrato a dos pagos legítimos del mismo importe con identificadores distintos y ajusta el saldo. Un filtro por importe los perdería. La política real se acuerda con el restaurante.

#### C. La entrega fantasma · 2 h, con una ronda que puedes correr desde esta nota

**Aprendes** a traducir el vocabulario del cliente en tipos, nombres y pruebas. [Matt 11 nov](https://x.com/mattpocockuk/status/2120503390333768170) lleva las palabras al código. [Lauren 12 oct](https://x.com/poteto/status/2109885001584292091) explica por qué importa conocerlas. [Boris 10 sep](https://x.com/bcherny/status/2098210282464247871) describe mantener una caja negra con propiedades y mediciones.

**Puesta en escena.** Simula una orden de diez cajas para un solo almacén. Define con quien conoce el proceso qué significan recibido, aceptado y disponible antes de aplicar esto a TACSA. Para el ejercicio cuentan recepciones aceptadas. Cada ID representa un solo evento. Repetirlo con otra cantidad exige revisión. Solo en este ejemplo la suma aceptada no puede pasar de diez. El archivo de entrada es inventado.

**Apuesta antes de correr.** Dos importadores muestran diez al final. ¿Cuál hizo mal el trabajo? Copia el bloque en `reto.cjs` en una carpeta de práctica y ejecuta `node reto.cjs` si tienes Node. El programa incluye un error intencional. Lee el fallo antes de pedir un arreglo.

```js
const assert = require('node:assert/strict')
const entradas = [['R1', 4], ['R1', 4], ['R2', 6], ['R1', 5]]
let total = 0
const historial = entradas.map(([id, cantidad]) => {
  total = Math.min(10, total + cantidad)
  return total
})
assert.equal(total, 10)
assert.deepEqual(historial, [4, 4, 10, 10])
```

<details>
<summary>Ver el engaño, una solución mínima y el caso reservado</summary>

El tope disimula el error. La secuencia incorrecta es 4, 8, 10, 10. El segundo paso ya falseó el inventario. Incluso con totales correctos faltaría avisar del conflicto. Prueba esta sustitución del cálculo, conservando las dos aserciones finales.

```js
const vistos = new Map()
const estados = []
let total = 0
const historial = entradas.map(([id, cantidad]) => {
  if (vistos.has(id)) {
    estados.push(vistos.get(id) === cantidad ? 'repetida' : 'conflicto')
  } else if (!Number.isInteger(cantidad) || cantidad <= 0 || total + cantidad > 10) {
    estados.push('revisar')
  } else {
    vistos.set(id, cantidad)
    total += cantidad
    estados.push('aceptada')
  }
  return total
})
assert.deepEqual(estados, ['aceptada', 'repetida', 'aceptada', 'conflicto'])
```

Revancha en una corrida limpia con R1 de 4, R2 de 4 y R3 de 3. Espera 4, 8, 8 y revisión en el último paso. Detecta a quien deduplica por cantidad. Cambia también las expectativas del ejemplo. Como ejercicio extra procesa de nuevo el lote sin reiniciar el registro. En el primer lote no deben aparecer nuevas aceptaciones.

</details>

**El siguiente cambio** separa traducir la fila de decidir su efecto. Conecta esa decisión a la ruta local auténtica usando datos sintéticos y una vista previa del cambio de existencias. El ejemplo en memoria pierde los IDs al reiniciar y no controla concurrencia. Para subir de nivel, reinicia a mitad del lote, simula dos lectores y exige que registro y saldo cambien juntos o ninguno. Prueba en base desechable. Conserva las filas en conflicto para revisión. Si no conoces el alcance de un ID entre órdenes o almacenes, detente a preguntarlo antes de diseñar la llave.

#### D. La mesa de revisión · 10 min por ronda

**Aprendes** a pedir la evidencia que falta antes de aprobar. Se gana por explicar qué dato cambiaría tu voto. Las opciones se basan en incidentes, la puntuación es propuesta.

**Ronda 1.** Tres agentes enfrentan un bug. A encontró la causa y abrió PR. B hizo un arreglo y 300 líneas de pruebas. C encontró un PR pequeño ya abierto. ¿A cuál le das los siguientes diez minutos? Escribe la prueba que exigirías antes de ver el desenlace.

<details>
<summary>Qué observó Theo y cómo puntuarte</summary>

[Theo 12 oct](https://x.com/theo/status/2109874961070616654) describe las tres opciones. Después escribió «Just confirmed that GPT-6.1 Sol's fix would not have even worked 🙃» [Theo 12 oct](https://x.com/theo/status/2109875105035894846). Era B. Eso tampoco demuestra que C funcione. Un punto por buscar trabajo previo, uno por aplicar la misma reproducción a los candidatos y otro por comprobar base y archivos cambiados. Si escogiste A con esas precauciones, tu razonamiento cuenta.

</details>

**Ronda 2.** El revisor encontró cinco problemas, todos en archivos que tú no recuerdas tocar. ¿Pides cinco parches, cambias de modelo o verificas qué revisó?

<details>
<summary>Qué pedir en el hilo</summary>

«It ran the wrong diff command and reviewed the last 5 PRs that merged.» [Theo 24 ago](https://x.com/theo/status/2092129525471887748). Pide identificadores de base y punta, lista de archivos y evidencia de un hallazgo en ese intervalo. Comprueba aparte los cambios sin commit. Gana quien detecta que un informe preciso puede corresponder a otro cambio.

</details>

**Ronda 3.** Una optimización ahorra memoria. ¿Qué condición pondrías antes de conservarla en la búsqueda de pedidos del POS?

<details>
<summary>La cifra que faltaba</summary>

En sus propios datos, Theo encontró «it saves around 16mb memory total, and makes searching long threads about 4x slower.» [Theo 10 nov](https://x.com/theo/status/2120336062031728728). Juega con una lista larga y otra corta de pedidos ficticios. Conserva exactitud de resultados y mide latencia con la misma consulta, dispositivo y estado de caché antes y después. Aciertas si fijas el límite tolerable antes de ver los resultados y descartas la mejora cuando lo rompe.

</details>

#### E. Suelta el volante por etapas · 90 min y una prueba de apagado

**Aprendes** a poner límites a la autonomía. [Dex 29 jul](https://x.com/dexhorthy/status/2082615161819717857) separa qué dispara el trabajo de lo que controla su calidad. [Boris 23 nov](https://x.com/bcherny/status/2124961488691740941) recomienda observar las aprobaciones primero. [Theo 12 dic](https://x.com/theo/status/2131866365023965508) describe evitar despertar a un agente si no hay nada que hacer.

**Juega a ser el sistema de CI.** Usa archivos locales como eventos, sin conectar cuentas. Introduce en desorden una falla de la versión A, la misma falla repetida, un éxito de B y una notificación tardía de A. La rutina primero comprueba la versión vigente. Esperas como máximo un borrador para A mientras esté vigente, ninguno después de B, cero publicaciones. Después quita el identificador de versión y exige que se detenga. El contador de llamadas debe quedarse en cero cuando no hay trabajo.

**Ascenso.** Primero clasifica en silencio y compara con Mario. Después genera un borrador. Luego permite un parche en rama aislada con dos intentos y reloj. Integra tú solo después de revisar evidencia y permisos. Reproduce el evento con la rutina apagada y confirma que no hace nada. Si confunde clientes, actúa sobre una versión vieja o produce dos efectos, vuelve al nivel anterior. El resultado es una regla probada y un interruptor funcional.

#### F. Laboratorio de agentes · 2–4 h opcionales

**Aprendes** a distinguir una preferencia de un resultado. [Lauren 3 dic](https://x.com/poteto/status/2128595523787431957) plantea réplicas aisladas y juicio ciego. [Theo 26 oct](https://x.com/theo/status/2114955695434993702) arma casos a partir de fallas de herramientas. [Dex 27 oct](https://x.com/dexhorthy/status/2115115507183685850) vuelve a probar lo viejo tras cada requisito nuevo.

1. Guarda un fallo real reducido y un caso que sí pasa. Reserva otro caso que el agente no vea. Define por adelantado el criterio de éxito y el presupuesto.
2. Para evaluar una skill, usa el mismo modelo, esfuerzo, versión, datos, permisos y texto de tarea, con y sin la skill. Alterna el orden. Abre sesiones frescas, sin historial compartido ni acceso al parche rival. Si solo alcanza para un par, trátalo como exploración.
3. Si importa, repite tres pares. Para replicar el protocolo de Lauren se necesitan **tres condiciones por tres réplicas**, nueve corridas por tarea. Etiqueta a ciegas los diffs. Invalida corridas con filtraciones. Registra también fallos y tiempo humano, no solo la mejor vuelta.
4. Una salida inválida, un cobro doble o un cambio fuera de alcance descalifican esa corrida. Entre las que pasan compara minutos de corrección, costo disponible y facilidad para el siguiente cambio. Sin diferencia convincente, conserva lo más simple. Repite con una tarea nueva.
5. **Modo torneo.** Ahora sí compara sesiones de Codex, Claude Code o Grok Build disponibles con el mismo contrato de prueba. Si varían modelo y herramienta juntos, el resultado describe esa combinación. No atribuyas la diferencia a una sola pieza. Tu premio es borrar una instrucción inútil o descubrir un caso nuevo que conservar.


<a id="choques"></a>
## ¿A quién le haces caso cuando discrepan? (interpretación)

Antes de abrir una cita decide **qué cuesta deshacerlo, cómo sabrás si funcionó y quién va a vivir con el resultado**. Estas son reglas de decisión para Mario. Algunos autores discuten entre sí, otros describen entornos diferentes. Marco la diferencia.

### 1. ¿En qué gastar la siguiente ronda, revisar o ejecutar?

Boris dice «I could not imagine being productive without Claude Code Review.» [Boris 16 oct](https://x.com/bcherny/status/2111158313463525518). Lauren escribe «i now consider adversarial reviews mostly a waste of tokens.» [Lauren 2 nov](https://x.com/poteto/status/2117437607940681849). En la respuesta acota «to clarify i mean just having agents review code without running it empirically or using a deterministic checker like with formal verification» [Lauren 2 nov](https://x.com/poteto/status/2117440753551204735). Rasmic pone «if 5/5 score ready to merge» [Rasmic 2 dic](https://x.com/Rasmic/status/2128351848272728276) después de probar en preview.

**Decisión.** Si faltan los pasos para duplicar el cobro, gasta la ronda en reproducirlo. Si el fallo ya tiene prueba, que otro busque supuestos equivocados, ejecute un caso nuevo y muestre la diferencia. Para un cambio crítico, Mario revisa el diff y conserva la decisión de integrar. Cuenta defectos confirmados por minuto. El desacuerdo está en el valor marginal de otra lectura abstracta.

### 2. Revisar antes, después o por riesgo

«I review the commits after my agents merge them lol.» [Lauren 19 ago](https://x.com/poteto/status/2090105948430020818) frente a «humans need to review every one-way door PR that goes out» [Matt 4 nov](https://x.com/mattpocockuk/status/2117980688058343700). La misma Lauren aclara «some areas of the codebase that are more critical require human review» [Lauren 29 ago](https://x.com/poteto/status/2093624029504745541). Boris distingue «I read diffs when it's touching critical code» [Boris 10 sep](https://x.com/bcherny/status/2098210496109572123).

**Decisión.** Para una textura en una rama personal aislada, revisión posterior con una versión recuperable. Si modifica permisos, inventario, cobros o mensajes, revisión previa. Divide la preparación reversible de la activación [Matt 26 oct](https://x.com/mattpocockuk/status/2114749427889979405). Revertir código no retira un correo enviado. Ensaya el regreso antes del efecto.

### 3. ¿Sobra el texto o falta conocimiento del negocio?

«My software factory = agents.md + 5 skills» [Rasmic 1 sep](https://x.com/Rasmic/status/2094961656082079811). Boris en septiembre pide «Invest in your CLAUDE.md and skills» [Boris 10 sep](https://x.com/bcherny/status/2098217573276131577). En diciembre dice «Start by deleting your CLAUDE.md’s and other scaffolding, and turning off graph MCPs.» [Boris 23 dic](https://x.com/bcherny/status/2135852965693190250) y en el mismo hilo «I document product principles, design principles, and threat models in the code» [Boris 23 dic](https://x.com/bcherny/status/2135821797371326959). Rasmic le pide al bot aplicar la prueba de poda de Lauren, «@poteto @bot run this with rstack in mind as well» [Rasmic 4 dic](https://x.com/Rasmic/status/2128898111137312790). No reporta ahí un resultado.

**Decisión.** Si la prosa repite tipos, quítala en una copia y compara. Conserva el significado pactado de recepción parcial, los límites de acceso y el camino para probar. Si dos sesiones no hallan la entrada, añade un puntero. Mide si llegan a ella. La diferencia se resuelve por función del documento.

### 4. ¿Qué cuenta como código de mala calidad?

Intercambio directo. Lauren dice «slop is simply a slur and not a real objective definition.» [Lauren 11 oct](https://x.com/poteto/status/2109306518869008470). Dex contesta «I think it is fine to use “code that is hard to change” as a definition of slop.» [Dex 11 oct](https://x.com/dexhorthy/status/2109369675268395316). Lauren precisa «i did mean maintainability as defined by humans, i think agent maintainability is very important» [Lauren 11 oct](https://x.com/poteto/status/2109384476707168646).

**Decisión.** Usa la objeción de Lauren cuando el juicio se reduce a que no te gusta el estilo. Usa la definición de Dex para pedir una segunda modificación sin romper la anterior. Prueba agregar devoluciones parciales y mide pasos, archivos que debían cambiar juntos, tiempo de corrección y regresiones. Si Mario tampoco puede explicar el saldo, aún falta trabajo.

### 5. ¿Varios proyectos o una sola meta?

Lauren cuenta «i now routinely have at least 10 projects running in parallel» [Lauren 24 sep](https://x.com/poteto/status/2103252563999232092). Dex pide «Do fewer things in parallel, do them very well, optimize for getting incremental value out to users, FOCUS» [Dex 1 oct](https://x.com/dexhorthy/status/2105698983142449180). Boris describe «Claude then orchestrates subagents to do the work, and bubbles up to me when it needs help.» [Boris 23 dic](https://x.com/bcherny/status/2135821783450460597).

**Decisión.** Para una tarde de escuela, una entrega activa. Durante una compilación admite otra tarea independiente con prueba barata. Para una misma meta sí puedes dividir diagnóstico y construcción de datos. Si terminas con dos diffs sin revisar, no abras un tercer frente. Cuenta entregas revisadas y tiempo esperando a Mario, no hilos.

### 6. ¿Worktree desde el plan o máquina por agente?

«worktrees are dead. cloud agents are the future.» [Lauren 13 ago](https://x.com/poteto/status/2087977008253071816) frente a «now we pull the worktree step to the front and it’s soooo much better» [Dex 11 ago](https://x.com/dexhorthy/status/2087179418813026482). Lauren busca computadoras donde sus agentes usen la interfaz. Dex quiere poder experimentar mientras planea.

**Decisión.** Para dos prototipos locales que tocarán archivos, separa directorios de trabajo, puertos y datos temporales desde el inicio. Para dos pruebas que pelean por foco de pantalla, usa sesiones o máquinas independientes autorizadas, o ejecútalas en serie. Un directorio aparte no separa credenciales ni bases. Si el fallo depende de la GPU local, reprodúcelo ahí.

### 7. ¿Puede un agente mirar el trabajo del otro?

«I love seeing my agents spying on other work in other threads/worktrees to make things easier for themselves» [Theo 10 oct](https://x.com/theo/status/2109141028636971062) frente a «Audit transcripts for leaks (verify which files were actually opened vs just sitting in the system prompt).» [Lauren 3 dic](https://x.com/poteto/status/2128595523787431957). Es una tensión entre colaboración y medición.

**Decisión.** Para entregar rápido en el mismo proyecto autorizado, buscar un PR existente es valioso. Para comparar dos soluciones independientes, oculta la alternativa y el caso reservado hasta que ambas terminen. Si hubo acceso cruzado, el trabajo puede seguir sirviendo, pero la comparación deja de ser ciega. Nunca cruces datos entre clientes.

### 8. ¿Personajes o procedimientos?

Respondieron a la misma pregunta de @amorriscode. Lauren, «personally, i think it's a useful tool for the human to manage and organize their work.» [Lauren 12 oct](https://x.com/poteto/status/2109774976987660343). Dex, «but if you’re naming your agents or modeling them as “adversaries” you’re mostly just playing house» [Dex 12 oct](https://x.com/dexhorthy/status/2109792508347826684). Él sí admite procedimientos encapsulados.

**Decisión.** Ponle un nombre al hilo si te ayuda a recordar dónde quedó la tarea. Al evaluarlo, exige una operación comprobable, como detectar una recepción repetida. Si cambiarle el personaje no cambia lo que prueba, quita esa parte. Sirve como recurso de juego, no como garantía de independencia.

### 9. ¿Evaluación controlada o escuchar al usuario?

Matt sobre sus skills, «So I prefer to listen closely to user feedback instead of trying to emulate it ahead of time.» [Matt 1 oct](https://x.com/mattpocockuk/status/2105573381265301884). Lauren propone «Run 3 fresh isolated replicates per condition» [Lauren 3 dic](https://x.com/poteto/status/2128595523787431957). Theo reporta «My eval had over 80 cases, and Opus failed over half of them.» [Theo 26 oct](https://x.com/theo/status/2114955695434993702).

**Decisión.** Para saber si el cliente entiende un botón o si una pregunta estorba, observa a una persona. Para detectar si el importador se salta filas, conserva casos repetibles. Convierte el tropiezo observado en prueba si hay un resultado inequívoco. Con tiempo limitado no mantengas una batería cara para una elección de gusto.

### 10. ¿Plan completo, preguntas o prototipo?

Matt dice «If the diff is tiny, DON'T grill» [Matt 8 oct](https://x.com/mattpocockuk/status/2108216899439894574). En el hilo añade «for high-fidelity work you don't want discussion, you want rapid iteration on a prototype» [Matt 8 oct](https://x.com/mattpocockuk/status/2108263627476303972). Lauren, «i like not having a spec and keeping it fluid and iterative.» [Lauren 13 dic](https://x.com/poteto/status/2132243920314872156). Dex, «expected pain = P(you'll have to change it) × how painful the change is» [Dex 29 jul](https://x.com/dexhorthy/status/2082510831858893115) y «I don't think its in conflict with the @poteto way» [Dex 28 ago](https://x.com/dexhorthy/status/2093461423578059176). Theo distingue «You can still plan without plan mode lol» [Theo 14 ago](https://x.com/theo/status/2088337970021708228).

**Decisión.** Texto reversible, petición directa. Cámara difícil de describir, dos variantes. Significado de pagada, preguntas y ejemplos antes de tocar código. Para una línea que envía un correo quizá no necesitas plan largo pero sí revisión previa. El mismo Matt separa esas decisiones [Matt 8 oct](https://x.com/mattpocockuk/status/2108298232900264020).

### 11. ¿Entender con un video o entrar al código?

Boris dice «I like using interactive artifacts and videos to get a high level understanding of the code.» [Boris 23 dic](https://x.com/bcherny/status/2135821803000156538). Matt responde a la complejidad con «Consistent domain language, condensing functionality into deep modules and READING ACTUAL CODE is better» [Matt 16 ago](https://x.com/mattpocockuk/status/2089017494237290740). Theo matiza «Understanding the code and reading the code are different things» [Theo 9 ago](https://x.com/theo/status/2086558653688250416). Dex agrega «if you don't read the code, please at least read the evals» [Dex 22 nov](https://x.com/dexhorthy/status/2124666271530995771).

**Decisión.** Usa el video para ubicar dónde se calcula el total. Cierra la explicación y predice qué pasa si llega una confirmación tarde. Lee el evento, la escritura y la prueba. Si no puedes rastrear la operación hasta el saldo, la explicación se quedó corta.

### 12. ¿Quién diseña el sistema a largo plazo?

Boris reconoce «Claude can code, but it cannot yet do everything that goes into engineering.» [Boris 23 ago](https://x.com/bcherny/status/2091589188298891264). Matt le contesta «But I've seen no evidence that it can think strategically.» [Matt 23 ago](https://x.com/mattpocockuk/status/2091620519376544153). El 7 de octubre escribe «Agents are actually really good at strategic programming» [Matt 7 oct](https://x.com/mattpocockuk/status/2107864881508540874) y cuestiona sus incentivos. El 12 vuelve a decir «Agents are bad at strategic thinking» [Matt 12 oct](https://x.com/mattpocockuk/status/2109624381949497485). Son formulaciones incompatibles si se leen como reglas universales.

**Decisión.** Pide al agente dos diseños para persistir los movimientos y el costo de modificarlos. Que Mario elija qué dato manda y por qué. Revela un nuevo requisito y comprueba cuál diseño resiste. En el experimento preliminar de Dex, «the tests written early locked in bad behavior» [Dex 27 nov](https://x.com/dexhorthy/status/2126446998543118515). Pruebas verdes pueden defender la regla equivocada.

### 13. ¿Exigir más esfuerzo o gastar menos?

Boris reporta «For complex visual stuff with Opus xhigh/max, but 95% of the time I stick to medium.» [Boris 7 oct](https://x.com/bcherny/status/2108007305463869649). Theo pasa de «I use Opus 5.6 on high usually.» [Theo 21 dic](https://x.com/theo/status/2135155756668477687) a «Medium scored better than high.» [Theo 24 dic](https://x.com/theo/status/2136019536705200493) en su evaluación. Dex aclara que en su prueba los modelos Astra y Sol «seem to perform better on xhigh, for this benchmark» [Dex 27 oct](https://x.com/dexhorthy/status/2115115507183685850).

**Decisión.** Empieza con esfuerzo medio si existe esa opción. Sube una vez en el mismo problema difícil, con igual presupuesto y prueba. Mantén el nivel alto solo si detecta el fallo que antes se escapaba y compensa el costo. No extrapoles entre modelos o baterías.

### 14. ¿Programar una rutina o esperar un evento?

Boris, «I use routines for a whole bunch of maintenance-style tasks every week» [Boris 23 dic](https://x.com/bcherny/status/2135821792099041602). Lauren, «ask your bot to convert your routines to event based ones so it only wakes when it needs to!» [Lauren 1 dic](https://x.com/poteto/status/2127826975704088770). Theo, «Run a script before waking an agent and skip the run entirely if there's nothing to do.» [Theo 12 dic](https://x.com/theo/status/2131866365023965508).

**Decisión.** Si puede haber deterioro silencioso, haz una revisión periódica de bajo costo, por ejemplo comprobar que todavía abre la ruta de prueba. Si recibes una falla puntual, procesa el evento una vez. Si se pierden notificaciones, concilia contra el registro a intervalos. El agente entra cuando hay algo que investigar.


<a id="puentes"></a>
## Diez conexiones que la guía deja separadas (interpretación)

| Pista en el corpus | Qué cambia en la práctica de Mario |
|---|---|
| **1. La prueba también está bajo sospecha.** Matt advierte «But automated checks can lie» [Matt 18 sep](https://x.com/mattpocockuk/status/2100962855033950546). Lauren nombra «Mutation testing, which checks whether your tests would actually catch a bug» [Lauren 7 dic](https://x.com/poteto/status/2130046873268334977). Boris parte de regresiones históricas [Boris 25 dic](https://x.com/bcherny/status/2136639215517786301). | El D19 ya contiene la mejor técnica. Cada reto debe pedir un cambio deliberadamente incorrecto que la prueba detecte. Guarda por qué falló. |
| **2. Del dictado al permiso.** Theo perdió una negación, «somehow the word "never" got dropped.» [Theo 13 sep](https://x.com/theo/status/2099289935908127050). Lauren pide reformular [Lauren 28 sep](https://x.com/poteto/status/2104744961904394699). Matt cita esa práctica y la reduce a «Restate my intent before continuing» [Matt 1 oct](https://x.com/mattpocockuk/status/2105628270930845990). | Dicta una petición del POS. Revisa el texto, escribe por separado qué queda prohibido y comprueba permisos reales. Un resumen fiel de una transcripción equivocada sigue siendo peligroso. |
| **3. Una excepción útil a borrar documentos.** Lauren crea y mantiene el mapa [Lauren 30 jul](https://x.com/poteto/status/2082874054483255805) y aclara que sirve para llegar a las funciones desde la perspectiva del usuario [Lauren 8 oct](https://x.com/poteto/status/2108098335152521311). Tras escucharla Matt concede «So it sounds like navigation docs like this are worth it if they enable new behavior.» [Matt 25 sep](https://x.com/mattpocockuk/status/2103431302527508886). | Dale al hilo nuevo un reporte coloquial. Mide si encuentra la pantalla y la prueba. Guarda una fila por flujo con nombre del usuario, ruta, datos, comando y última comprobación. Elimina el párrafo que duplica el código. |
| **4. Del PR imaginado al publicado.** Matt propone incluir lenguaje de dominio, evidencia y riesgo [Matt 17 sep](https://x.com/mattpocockuk/status/2100521948786667822). Dex conversa con él [Dex 17 sep](https://x.com/dexhorthy/status/2100537593808945244) y publica la skill visual [Dex 17 sep](https://x.com/dexhorthy/status/2100558413314859118). Boris usa explicaciones interactivas al revisar [Boris 23 dic](https://x.com/bcherny/status/2135821803000156538). | Convierte D18 en una plantilla revisable. Qué cambia para el mesero, cómo verlo, qué puede salir mal, cómo desactivarlo y qué decisión necesita de Mario. |
| **5. El problema de Dex tiene una práctica de Boris.** Dex distingue disparador y control [Dex 29 jul](https://x.com/dexhorthy/status/2082615161819717857). Boris registra código sospechoso de estar muerto antes de retirarlo [Boris 13 ago](https://x.com/bcherny/status/2088014489438621990). Theo exige revisar entradas indirectas [Theo 24 dic](https://x.com/theo/status/2136193762397438207). | Antes de eliminar la importación vieja de TACSA, busca tareas programadas y consumidores indirectos. Ensaya con datos históricos sintéticos, mide uso en un entorno permitido y conserva una salida de regreso. Una semana sin actividad no descarta un cierre mensual. |
| **6. De cien scripts a una herramienta que se pueda comprobar.** Theo cuenta que los agentes escribieron más de 200 scripts para vigilar PRs [Theo 7 oct](https://x.com/theo/status/2107765823637168287), que la integración rompió cosas [Theo 7 oct](https://x.com/theo/status/2107766038280704020) y luego reporta menos llamadas [Theo 24 oct](https://x.com/theo/status/2114194770209947674). Lauren prefiere una CLI pequeña [Lauren 31 ago](https://x.com/poteto/status/2094457600259842065). | Cuando el agente vuelva a improvisar cómo abrir la plaza, consolida un comando local con entrada, salida y errores claros. Mide tiempo y fallas en tres arranques limpios antes de hacerlo obligatorio. |
| **7. La arquitectura también se aprende jugando.** Lauren identifica rutas que corren en cada cuadro y limita asignaciones [Lauren 1 nov](https://x.com/poteto/status/2117043478140276847). Boris combina perfilador y datos [Boris 22 ago](https://x.com/bcherny/status/2091308045284585724). Theo encontró una mejora de memoria que costaba búsquedas lentas [Theo 10 nov](https://x.com/theo/status/2120336062031728728). | Recorre la misma calle en el mismo equipo. Compara el tiempo por cuadro, incluidos los cuadros lentos, y la respuesta al control. Si no hay evidencia de que asignar memoria sea la causa, no importes el lint de otro motor. |
| **8. El fracaso de los agentes puede ser la clase más avanzada.** Theo tuvo que instrumentar, leer y formular hipótesis [Theo 23 dic](https://x.com/theo/status/2135899342976512427). Dex le contesta «Maintain touch with the systems you’re building plz fam» [Dex 23 dic](https://x.com/dexhorthy/status/2135910565717700745). | Tras dos intentos sin avance, quita el teclado al agente. Mario escribe dos explicaciones rivales y diseña una medición que las separe. Ejemplo, tiempo de consulta contra tiempo de render de la tabla de pedidos. |
| **9. Memoria operativa para que el bot no haga cinco veces el mismo trabajo.** Lauren recomienda «connect an issue tracker as a queue and as a form of memory» [Lauren 6 oct](https://x.com/poteto/status/2107513933838065821). Theo anuncia «Webhook tasks got filters and dedupe» [Theo 20 oct](https://x.com/theo/status/2112741450232508471). Dex reporta envíos accidentales [Dex 6 ago](https://x.com/dexhorthy/status/2085370212552241330). | Ensaya cinco reportes del mismo error. Debe quedar un borrador con cinco referencias y cero envíos. Añade un sexto reporte parecido con distinta causa. Agrupar todo también pierde. |
| **10. Una retrospectiva se tiene que poder deshacer.** Matt pide «we need to /retro whether our /retro changes actually made a difference» [Matt 3 nov](https://x.com/mattpocockuk/status/2117589185825829324). Dex guarda ejecuciones buenas [Dex 23 oct](https://x.com/dexhorthy/status/2113777513675801074). Theo convierte fallas en evaluaciones [Theo 24 dic](https://x.com/theo/status/2136193760891724100). | Guarda un éxito para que no empeore y un fallo para que mejore. En la siguiente tarea retira la regla si estorba, corrígela si no ayudó y mantén solo lo que cambió una decisión. |

<a id="guia"></a>
## Auditoría del sitio, en orden de lectura (interpretación)

### Portada, navegación y operación

Abrí [la guía](../index.html) servida por HTTP local. A 1,402 × 877 medí 50,630 px de alto, unos 58 altos de pantalla. El menú fijo ocupó 144 px. Los principios empezaron en el píxel 4,324 y la primera sección temática en el 13,204. Diseño ocupó 345 px, Auditoría 5,553. La guía tiene 14 secciones y 133 artículos HTML, incluidos los de cronología. El tamaño depende de la ventana. No es una medición de abandono.

- **A favor.** Alto contraste en el código, enlace para saltar al contenido, fuentes locales y externas juntas, soporte de movimiento reducido y división por tareas. El encabezado sí deja claro el intervalo del archivo.
- **Fricción.** El menú muestra el mismo nombre para `plan.html` y `#plan`. El segundo destino es otra llamada al primero. El estilo de [navegación](../styles.css) cambia a desplazamiento horizontal por debajo de 880 px. Dejaría tres accesos persistentes, reto actual, buscar una decisión y biblioteca. El resto en un índice desplegable con conteos y enlaces profundos por tarjeta.
- **Acción.** [El script](../app.js) copia el `pre` completo, incluidos marcadores y órdenes de publicar. En la ruta alternativa ignora el valor booleano de `execCommand` y puede mostrar éxito si devuelve falso. Separar ver original, copiar pedido limitado y copiar comando. Mostrar destino (terminal, chat o atajo), alcance y resultado en una región accesible. Nunca cambiar una cita para hacerla ejecutable.
- **[Lector](../leer.html).** Valida rutas y presenta el texto con `textContent`, buena base. Por HTTP abrí el hilo de Lauren y vi ambas partes más la extracción automática. El título es la ruta, las URLs dentro del texto no son enlaces y el regreso apunta al inicio. Pasar ID, resaltar la parte exacta, distinguir interlocutor y extracto, volver al día o tarjeta. El [README](../README.md) ofrece abrir el HTML directo. El lector usa `fetch`, así que conviene recomendar HTTP y ofrecer el archivo directo si falla. No probé todos los navegadores con `file://`.

### [Empieza aquí](../index.html#empieza)

Buen inventario de prácticas. Siete de sus diez tarjetas iniciales se apoyan en Lauren. El problema es la secuencia. La segunda ya pide modificar CI, podar texto y evaluar nueve corridas por tarea antes de que la cuarta aclare el objetivo.

| Tarjeta | Conservar y cambiar |
|---|---|
| 1 · pstack | Mantener la CLI y datos de prueba. Primero intenta una vuelta. «I actually recommend people to start with 0 skills and then observe for themselves where the failure modes are.» [Lauren 11 sep](https://x.com/poteto/status/2098637947021205856). Si ya tienes pstack, reutiliza lo que abra la app. |
| 2 · Poda | Guardar el protocolo íntegro [Lauren 3 dic](https://x.com/poteto/status/2128595523787431957) en el laboratorio. Al iniciar, identificar una sola instrucción cuyo efecto puedas comprobar. |
| 3 · Correcciones | Buen orden [Lauren 16 ago](https://x.com/poteto/status/2089067865098113024). Dar a escoger entre cambiar el tipo, añadir una prueba o documentar una excepción. No confundir revisión humana al final de una jerarquía preventiva con permiso para saltársela. |
| 4 · Reformular | Mover a primera acción. Separar el dictado opcional [Lauren 28 sep](https://x.com/poteto/status/2104745542828122358) del pedido de resumen [Lauren 28 sep](https://x.com/poteto/status/2104744961904394699). |
| 5 · Verificable | Mover junto a 4. A la pregunta de [Matt 5 nov](https://x.com/mattpocockuk/status/2118313863917564136) agregar cómo se vería un falso éxito. |
| 6 · Principios | Antes de crear tres skills [Lauren 28 dic](https://x.com/poteto/status/2137630422595231887) exigir una decisión que el principio cambió [Lauren 14 oct](https://x.com/poteto/status/2110496830429839869). |
| 7 · Prototipos | Conservar imágenes comparables de [Lauren 9 sep](https://x.com/poteto/status/2097732320606507506). Resolver parámetros antes de copiar. Ocultar modelo hasta votar. |
| 8 · Bot | El paso de confirmar es valioso [Lauren 18 nov](https://x.com/poteto/status/2123159537016533493). Moverlo después de ejecutar el proceso a mano. |
| 9 · Retro | Pedir dos sesiones disponibles, sin mezclar transcripciones de clientes. Escalar a diez cuando existan [Matt 2 oct](https://x.com/mattpocockuk/status/2105951409887949107). |
| 10 · Remoto | Conservar como salida si la computadora local limita una prueba [Theo 25 sep](https://x.com/theo/status/2103710437951131865). Antes medir el cuello de botella y revisar qué datos se copiarán. |

### [Underlying Principles](../index.html#principios)

Traduciría el título a **Reglas que puedes poner a prueba**. La aplicación semanal y el vínculo al día ya hacen el trabajo difícil. Las ocho matrices repiten 288 celdas. Conté 103 positivas y 48 citas visibles. No hay vínculo por celda. [La función que pinta las matrices](../principles.py#L442) usa listas de meses y traduce cada espacio vacío a una negativa para lectores de pantalla. No se distingue mes sin archivos, evidencia no seleccionada y desacuerdo. Además, con 17 marcas el quinto principio supera al tercero con 10. El orden puede ser editorial, pero falta explicar cómo se pondera la fuerza.

| Principio | Qué salvar | Dónde falla y qué mostrar al abrirlo |
|---|---|---|
| 1 · Cerrar el ciclo | Seis autores y un recorrido concreto. | Una captura puede documentar el mismo bug que el agente ignoró [Theo 13 sep](https://x.com/theo/status/2099343981025038615). Exigir un caso que debe fallar. |
| 2 · El código es el entorno | El sitio del cliente hace cercana la arquitectura. | El ejemplo de Theo sobre dividir trabajo [Theo 30 jul](https://x.com/theo/status/2082792644737208446) es indirecto para lints. Usar el caso de ruta por cuadro de Lauren [Lauren 1 nov](https://x.com/poteto/status/2117043478140276847) y pedir un intento prohibido. |
| 3 · Prosa vieja | Explica por qué caduca una especificación. | El borrado sin comparación omite los mapas que Matt sí conservaría [Matt 25 sep](https://x.com/mattpocockuk/status/2103431302527508886). La celda de Theo en agosto amerita revisión por [Theo 27 ago](https://x.com/theo/status/2093132788258275586), aunque habla de distracción, no de caducidad. |
| 4 · Alinear | Reformular antes del cambio es comprobable. | Falta Matt en noviembre, «If you start by explaining your proposed solution, the agent will stick to it.» [Matt 9 nov](https://x.com/mattpocockuk/status/2119888414736859356). Reescribir un pedido que ya impone la solución. |
| 5 · Juicio | Excelente separación entre priorizar e implementar. | No presentar la incapacidad estratégica como estable. Ver choque 12. Mostrar el caso que cambió el criterio de Mario. |
| 6 · Desconfiar del resultado | Buena invitación a jugar el flujo. | Matt queda vacío en todos los meses pese a [Matt 18 sep](https://x.com/mattpocockuk/status/2100962855033950546) y [Matt 27 oct](https://x.com/mattpocockuk/status/2115095830797406478). El control negativo distingue esta tarjeta de la 1. |
| 7 · Fallo repetido | D19 prueba la defensa y debe ser el ejemplo central. | La regla de dos repeticiones es editorial. Un solo cobro doble amerita protección. Boris da una meta y un resultado mucho menor [Boris 25 dic](https://x.com/bcherny/status/2136639215517786301). |
| 8 · Plan justo | Incluye el costo de pasarse. | La acción semanal vuelve a fijar 30 minutos. Aplicar el costo de rehacer [Dex 29 jul](https://x.com/dexhorthy/status/2082510831858893115) y la excepción de tarea chica [Dex 9 oct](https://x.com/dexhorthy/status/2108588513436582357). |
| Descartados | Es honesto separar moda y principio. | Dar fuentes junto a cada descarte. Corregir revisión y mantenibilidad con [Lauren 2 nov](https://x.com/poteto/status/2117440753551204735) y [Lauren 11 oct](https://x.com/poteto/status/2109384476707168646). Mantener lenguaje de dominio como destreza práctica aunque no haya consenso sobre DDD. |

### Los nueve temas

| Página o sección | Qué funciona | Hueco, desgaste o riesgo y cambio recomendado |
|---|---|---|
| [1 · Planear](../index.html#planear) | Del reporte al tutorial y al diseño. Buena comparación entre prescribir pasos y pedir un resultado. | Arranca con Slack y virtualización ajenos. Abrir con un ticket del mesero. Hacer elegir entre aclarar, prototipar o construir. Usar la respuesta que matiza el tamaño del diff [Matt 8 oct](https://x.com/mattpocockuk/status/2108298232900264020). Dejar instalación de RPI como opcional. |
| [2 · Verificar](../index.html#verificar) | Distingue preview, control de la app y búsqueda de contraejemplos. | 23 bloques juntan explicación visual, prueba y aprobación. Etiquetar qué prueba cada uno. Un diagrama no ejecuta. Un contraejemplo en un modelo es una sospecha [Boris 23 sep](https://x.com/bcherny/status/2102898067133595992). Pasar de clic a prueba de propiedad con el POS. |
| [3 · Reglas](../index.html#reglas) | Conserva el resultado adverso del experimento de propiedad de código [Dex 27 nov](https://x.com/dexhorthy/status/2126446998543118515). | Eliminar skills porque el modelo puede redactarlas confunde describir con ejecutar. El propio Dex dice «I haven’t had to use it practically» [Dex 25 oct](https://x.com/dexhorthy/status/2114416594671857779). Probar la tarea sin skill primero. Evitar dar acceso global a Slack por rutina. |
| [4 · Contexto](../index.html#contexto) | Separar verificación automática, puntero y estándar [Matt 24 sep](https://x.com/mattpocockuk/status/2103108890787299645) facilita decidir. | Mezcla 14 tarjetas, desde módulos hasta tono. Separar navegación, transferencia y preferencias. Los 5,000 tokens son una heurística, «Yeah it's vibes» [Matt 18 oct](https://x.com/mattpocockuk/status/2111735803680584096). Si hay un archivo grande, medir si el agente encuentra la entrada correcta antes de prohibirlo. |
| [5 · Auditar](../index.html#auditar) | Medir antes y después, contraargumentar y separar cambios reversibles son buenas prácticas. | 11 de 15 fuentes distintas son Theo. Diez prompts consecutivos vienen de un hilo para gastar cuota antes de un reinicio [Theo 24 dic](https://x.com/theo/status/2136193752117252340). Aclara que probó casi todos o variantes [Theo 24 dic](https://x.com/theo/status/2136193769913581966). Separar solo lectura, parche, apertura de PR y fusión. Sustituir seis meses de historial, 30 agentes y diez corridas indiscriminadas por un caso con tope y criterio de abandono. |
| [6 · T3 Code](../index.html#t3) | Diagnóstico de consumo y ejemplos de conexión. | Empieza conectando servicios y habla de hardware antes de enseñar hilo, rama, diff y cierre [Theo 2 oct](https://x.com/theo/status/2106146674561438124). Al trasladar un repo Theo menciona archivos ignorados como `.env` [Theo 20 oct](https://x.com/theo/status/2112496667236905046). No asumir que es lo mismo que conectar por SSH. La ruta de Gemini [Theo 22 nov](https://x.com/theo/status/2124665075638411641) tampoco garantiza acceso. Rasmic reportó una restricción [Rasmic 27 dic](https://x.com/Rasmic/status/2137066577992524117) sin establecer la causa. |
| [7 · Grok Bot](../index.html#grok) | Entrevista, confirmación y mapa de funciones. | Mezcla Cursor, Grok Bot y rutinas de Claude Tag. Identificar qué ejecuta cada ejemplo. El flujo de [Lauren 6 oct](https://x.com/poteto/status/2107510472601985336) contempla fusión tras una hora sin objeción. Para un estudiante en clase, silencio no equivale a revisión. Añadir duplicados, aprobación explícita y apagado. |
| [8 · Diseño](../index.html#diseno) | La referencia, sistema y ajuste anteceden a construir. | Una sola tarjeta. El autor anuncia cambios el 14 y el 15 de diciembre [Rasmic 14 dic](https://x.com/Rasmic/status/2132624046114427151) [Rasmic 15 dic](https://x.com/Rasmic/status/2132956170763772299). El texto no da una nueva secuencia verificable. Fechar la del 6, conservarla como punto de partida y añadir prueba con persona, teclado, pantalla angosta, error y carga. |
| [9 · Stack](../index.html#stack) | Intenta ordenar el material para Mario. | Ocho pasos para hoy, dos mecanismos de verificación y ninguna ruta explícita para Grok Build. Sustituir por el recorrido siguiente. Mostrar la fuente al lado de cada paso. |

### Así se vería Para tu stack (interpretación)

1. **Un hilo por resultado en T3 Code.** Nombre corto, proyecto y versión base. Confirma dónde estás con `git status --short --branch` y `git rev-parse --short HEAD`. Lee el comando de arranque en el repo. Si ya hay cambios, identifícalos y usa una copia limpia para experimentar.
2. **Elige una herramienta que ya tengas.** Según [Theo 8 dic](https://x.com/theo/status/2130472508730290401), T3 admitía Claude Code, Codex y Grok Build. [Theo 22 oct](https://x.com/theo/status/2113424203345265053) distingue la interfaz del programa que ejecuta las herramientas del modelo. Confirma lo que ofrece tu instalación. No presupongas el mismo menú, skills o cuota.
3. **Una comprobación compartida.** En Codex o Grok Build pide el comando real del repo, ejecútalo y revisa la salida. Con Claude Code usa la misma prueba desde la skill de verificación si está disponible [Boris 23 dic](https://x.com/bcherny/status/2135821789733499201). Con pstack genera o mantén una guía solo si falta una forma repetible [Lauren 31 ago](https://x.com/poteto/status/2094457600259842065). En cualquier sesión que no reconozca la skill, pega el procedimiento. Mantén un único comando de verdad.
4. **Verifica el relevo.** En otra sesión, idealmente otra herramienta, entrega únicamente objetivo, commit o parche local, datos de prueba y comando. Compara lo que ocurrió con el resultado esperado. Revisa `git diff`, `git diff --cached` y `git status --short`, incluidos los archivos nuevos. Si no hay otra herramienta, basta una sesión limpia.
5. **Cierra o bloquea.** Registra qué faltó o qué pasó y archiva el hilo terminado. Si quieres lanzar tareas desde Grok Bot, trátalo como una integración aparte. Theo inicia ahí y luego continúa en T3 [Theo 22 dic](https://x.com/theo/status/2135556373266198849). El alumno debe poder completar todo el plan sin esa conexión.


### [Línea de tiempo](../index.html#linea) (interpretación)

Conservar el aviso de los huecos de Matt, Rasmic y Boris. Hoy son 27 tarjetas y 25 botones para copiar, hasta para anuncios. Cambiaría cada mes a una decisión que se revisa al conocer la siguiente evidencia. Mantener las fechas de cada respuesta, no heredar automáticamente la fecha del archivo.

| Mes | Qué sí enseña | Qué le falta para cambiar una decisión |
|---|---|---|
| Julio | Separa lanzar trabajo de comprobarlo [Dex 29 jul](https://x.com/dexhorthy/status/2082615161819717857). | El mes solo cubre tres días. Enlazar el costo de rehacer de Dex [Dex 29 jul](https://x.com/dexhorthy/status/2082510831858893115) con el debate de agosto. |
| Agosto | Prueba de estilo y retractación de Matt. | Ya hay artículo de `/show-me` [Dex 12 ago](https://x.com/dexhorthy/status/2087569590268391897). Añadir la revisión de commits posterior de Lauren y su excepción para zonas críticas [Lauren 19 ago](https://x.com/poteto/status/2090105948430020818) [Lauren 29 ago](https://x.com/poteto/status/2093624029504745541). |
| Septiembre | Documenta el uso visual en PRs y la crítica a compactar continuamente. | Ubicar `/show-me` como aplicación a revisión, luego enlazar la colaboración en `visual-pr` [Dex 17 sep](https://x.com/dexhorthy/status/2100558413314859118). Contrastar la recomendación de cinco skills con empezar sin ellas [Lauren 11 sep](https://x.com/poteto/status/2098637947021205856). |
| Octubre | Ajusta el detalle del plan y registra el esfuerzo del modelo. | Añadir el intercambio sobre mantenibilidad [Dex 11 oct](https://x.com/dexhorthy/status/2109369675268395316) y el problema del hilo equivocado [Theo 12 oct](https://x.com/theo/status/2109576403171872912). Pedir al lector que decida qué revisaría antes de aprobar. |
| Noviembre | El caso de Linear muestra cómo medir tokens y tiempo [Dex 22 nov](https://x.com/dexhorthy/status/2124624191563698426). | Incorporar el juego reproducible de Lauren [Lauren 1 nov](https://x.com/poteto/status/2117043478140276847) y el modo de observación de Boris [Boris 23 nov](https://x.com/bcherny/status/2124961488691740941). El último enlace de Matt es una pregunta sobre carga, útil para decidir cuándo dividir trabajo [Matt 25 nov](https://x.com/mattpocockuk/status/2125567797656977783). |
| Diciembre | Vuelve a verificación y eventos. | La tarjeta de nube enlaza al inicio del hilo. Usar la parte correcta [Boris 23 dic](https://x.com/bcherny/status/2135821785723757018), que conserva excepciones locales. Cerrar con el giro de Theo al medir el esfuerzo [Theo 24 dic](https://x.com/theo/status/2136019536705200493) y con Grok Build [Theo 8 dic](https://x.com/theo/status/2130472508730290401). |

### [Coincidencias y choques](../index.html#choques) (interpretación)

La idea de terminar cada disputa con una prueba es excelente. Revisaría las once tarjetas así.

| Tarjeta | Veredicto y sustitución |
|---|---|
| Verificar | Conservar. Diferenciar abrir la app, evaluar el resultado y autorizar que salga. |
| Automatizar correcciones | Conservar. Incluir el costo de una regla demasiado amplia y un caso legítimo que deba seguir pasando. |
| Contexto en archivos | Matizar. Dex distingue reanudar y colaborar de mantener enfoque [Dex 7 nov](https://x.com/dexhorthy/status/2119165267368698188). Incluir fecha de caducidad de planes y responsable de una decisión. |
| Planeación | Comparar una tarea pequeña contra otra grande cambia dos variables. Usar la misma tarea, sesiones limpias y mismo criterio, con y sin entrevista. |
| Instrucciones | El choque entre Rasmic y Lauren omite que él pidió probar su método. Ver 3 y 9 arriba. |
| Paralelismo | Un agente frente a dos otro día introduce aprendizaje y orden. Separar proyectos abiertos de subtareas. Ver 5. |
| Inglés técnico | Disputa real y de baja prioridad. Dex, «asking a model to use ASD-STE100 is probably your best lever for now» [Dex 3 ago](https://x.com/dexhorthy/status/2084306520955912548). Matt experimenta [Matt 4 ago](https://x.com/mattpocockuk/status/2084753070437609606) y reporta «BTW this didn't work» [Matt 7 ago](https://x.com/mattpocockuk/status/2085681281795232026). Para documentación técnica en inglés prueba si se entiende más rápido. Si el mesero no puede explicar el error en español, cambia el mensaje y pruébalo con él. |
| Leer código | El comentario casual de Theo [Theo 3 ago](https://x.com/theo/status/2084164134187532522) pesa menos que sus propias explicaciones [Theo 9 ago](https://x.com/theo/status/2086558653688250416) [Theo 23 dic](https://x.com/theo/status/2135899342976512427). Jugar el choque 11. |
| Leer un PR | Dex dice «I don’t read the pr descriptions anymore I just read this» [Dex 30 jul](https://x.com/dexhorthy/status/2082869797688320364). Rasmic pide «2) agent tests feature out (should be recording)» [Rasmic 2 dic](https://x.com/Rasmic/status/2128351848272728276). Compatibles. No deducir a qué apunta el demostrativo. Exigir diff correcto y prueba de uso. |
| Esfuerzo | Los dos admiten medio. El experimento de Dex limita la inferencia, «I ran each model and effort setting once.» [Dex 27 oct](https://x.com/dexhorthy/status/2115115507183685850). Cambiar por la secuencia de Theo del choque 13. |
| Prototipo y verificación | Compatibles. «vibe coding is great for prototypes, learning, side projects, feature-flagged previews, etc» [Dex 7 dic](https://x.com/dexhorthy/status/2130044688296214741) y «/create-verification-skill creates a skill that teaches your agent how to run, control, and debug your app.» [Lauren 30 jul](https://x.com/poteto/status/2082874054483255805). Un prototipo puede tener prueba manual desde el primer minuto. Automatizar cuando se repita. |

### [Invitación final](../index.html#plan) y [plan](../plan.html) (interpretación)

La promesa breve y los cuatro repasos sí ayudan a empezar. [El índice fuente](../plan-30-dias/README.md) ya trae una lista enlazada. [El generador](../build_plan.py) agrega otra, así que conté 60 enlaces a 30 días, sin casillas. Cada día presenta los mismos seis apartados y repite el rótulo de copia. Al terminar hay que volver al índice. Dejar una lista agrupada por entrega con progreso, tiempo y salidas cortas para cuando una herramienta no está disponible.

La semilla de X se lleva el cierre de las 30 sesiones. En D09 incluso da por realizada una comparación que la comprobación no exige. En D22 puede fallar la conexión y la semilla ya habla de haberla hecho. En D07 y D29 el crédito final solo apunta a Lauren aunque la sección de fuentes sí reconoce a los demás. Primero bitácora privada con resultado real y después, opcionalmente, una nota redactada por Mario sin datos de clientes. [Lauren 12 oct](https://x.com/poteto/status/2109885001584292091) da una razón útil para conservar la escritura propia.

<a id="dias"></a>
## Auditoría de las 30 páginas y su relevo práctico (interpretación)

Cada número enlaza la página inspeccionada. Cada fila conserva una virtud, marca el punto débil y deja una condición observable. Las letras remiten a las secciones nuevas. Un bloqueo bien descrito es avance, pero no demuestra dominio de la destreza.

| Día | Vale la pena | Cambio para que se juegue y se pueda comprobar |
|---|---|---|
| [01](../dia-01.html) | Prohíbe editar de entrada. | El fragmento solo pide reformular, sin incluir el problema. Escribe síntoma, esperado y límite. Corrige una suposición y confirma diff intacto. |
| [02](../dia-02.html) | Pide una prueba repetible. | Hoy basta que la proponga. Córrela contra la versión anterior y guarda la salida fallida o una línea base si es mejora. |
| [03](../dia-03.html) | Acepta que el entorno se puede trabar. | Crear una skill que no abre la app deja D04 sin base. Ofrecer ruta manual, identificar dependencia y separar bloqueado de verificado. |
| [04](../dia-04.html) | Lleva la prueba hasta la app. | El bloque explica cómo crear otra skill. Reutiliza la de ayer. Exige desde sesión limpia una acción y observación reales, con control que debe fallar. |
| [05](../dia-05.html) | Buena jerarquía de prevención. | Supone una corrección previa. Si no existe, siembra un error local. Explica por qué un tipo lo excluiría o muestra el test rojo y verde. |
| [06](../dia-06.html) | Contrasta tareas pequeñas y grandes. | Añade un cambio de una línea que envía correo. Elegir planificación y revisión por separado [Matt 26 oct](https://x.com/mattpocockuk/status/2114827895931576535). |
| [07](../dia-07.html) | Repaso de un flujo. | Las tres líneas de reflexión pueden ocultar que nunca corrió. Reproducir sin el chat. Si falla, revelar la pista mínima y regresar a D03. |
| [08](../dia-08.html) | Objetivo, esfuerzo y verificación en una tarjeta. | Integrarlo en D01. Sustituir copiar la lista por un encargo de Mario con tiempo y condición de paro [Boris 6 oct](https://x.com/bcherny/status/2107565388250874193). |
| [09](../dia-09.html) | Enseña a soltar el procedimiento. | La copia incluye «do it weekly.» [Boris 23 dic](https://x.com/bcherny/status/2135821793848156191) aunque tener CI no implica querer una rutina. Pedir solo el diagnóstico de una ejecución inestable, con evidencia del historial. |
| [10](../dia-10.html) | Primera transferencia en frío. | Tres decisiones obligatorias incentivan relleno. Guardar una decisión, alternativa rechazada y prueba asociada. El nuevo hilo debe ejecutarla. |
| [11](../dia-11.html) | Acota la tarea a proponer. | Contradicción directa con «Create a single PR.» [Matt 6 oct](https://x.com/mattpocockuk/status/2107433940638457866). Copiar solo un pedido de inventario, clasificar una línea y comprobar que no se escribió ni publicó nada. |
| [12](../dia-12.html) | Conecta diseño con cámara y escala. | Citar una regla no prueba que sirva. Presentar dos tomas y señalar cuál descarta la regla. Un archivo solo si aporta al relevo. |
| [13](../dia-13.html) | Evita recortar historial a mano. | Si no hay chat largo, solo queda tomar nota. Convertir en pista al atascarse. La crítica era al filtrado continuo [Theo 17 sep](https://x.com/theo/status/2100762304862384257). Añadir el matiz posterior de T3 [Theo 12 dic](https://x.com/theo/status/2131913873762771301). |
| [14](../dia-14.html) | Reabre una sesión sin copiar todo. | D10 ya hizo el resumen. Ahora esconder la solución y pedir un cambio compatible con la decisión. Evaluar resultado y tiempo de arranque. |
| [15](../dia-15.html) | Insiste en evidencia. | Dos palabras en inglés no definen qué medir. Dar dos capturas con la misma pantalla final y pedir el trayecto que prueba la diferencia. |
| [16](../dia-16.html) | Incluye alternativa manual a Greptile. | La lista puede ciclar hasta 5/5. Tope de dos intentos, evidencia del mismo commit y razón para no integrar si persiste un hallazgo. Ronda D. |
| [17](../dia-17.html) | Pone ejemplos de bordes reales. | Nombrar dos y probar uno deja el riesgo más caro sin cubrir. Elegir el peor antes de ejecutar, por ejemplo reintentar A tras reiniciar. Ronda B. |
| [18](../dia-18.html) | Contrastar explicación con la app. | Si la instalación falla, dibujar a mano entrada, decisión y efecto. El agente señala una línea por paso. Comprobar que la flecha final existe. |
| [19](../dia-19.html) | La lección más fuerte, reintroducir el error en una copia. | Adelantarla. El botón ordena «Look at every past bug and regression» [Boris 25 dic](https://x.com/bcherny/status/2136639215517786301). Fijar un solo caso y registrar fallo esperado, arreglo y control válido. |
| [20](../dia-20.html) | Distingue decisión y comentario redundante. | El original pide «delete the comment and file an issue» [Matt 20 nov](https://x.com/mattpocockuk/status/2123798388227403983), lint y skill. Un archivo, clasificación previa, cero issues. Solo conservar decisión sorprendente y difícil de revertir [Matt 20 nov](https://x.com/mattpocockuk/status/2123860597963894965). |
| [21](../dia-21.html) | Recupera el check previo. | Una skill o una frase no demuestran automatización. Otra sesión introduce la regresión y enseña qué la bloqueó y dónde se ejecuta. |
| [22](../dia-22.html) | Trae atajo exacto y acepta fallas. | [Theo 29 dic](https://x.com/theo/status/2137803098911539676) habla de Grok Bot. Para Grok Build comprobar que el hilo local puede arrancar el proyecto. Con Bot opcional, comprobar alcance con un proyecto ficticio. |
| [23](../dia-23.html) | Exige ver el hilo delegado. | «for any task where it is applicable» [Theo 9 nov](https://x.com/theo/status/2119994608516276256) excede una tarea chica. Encargar solo un diagnóstico de lectura, pedir ID de tarea, repo y versión y constatar que no apareció otro hilo. |
| [24](../dia-24.html) | Pregunta por confianza antes de automatizar. | Las dos copias anuncian VECTOR [Matt 20 nov](https://x.com/mattpocockuk/status/2123810087361810663). No contienen las preguntas. Enlazar a la tarjeta de Grok y ofrecer formulario propio de seis campos. Mover antes de D22. |
| [25](../dia-25.html) | Distingue evento y horario. | Un disparador escrito no prueba ejecución. Reproducir duplicado, evento tardío y silencio. Salida de E, un borrador a lo sumo y botón de apagado comprobado. |
| [26](../dia-26.html) | Pide números antes y después. | Los 500 ms son un ejemplo [Boris 23 dic](https://x.com/bcherny/status/2135821801209184764). Definir inicio y fin, dispositivo, caché y una segunda métrica. Cinco repeticiones por versión y mediana como exploración. Parar aunque no se alcance la meta. |
| [27](../dia-27.html) | Permite diseñar sin las herramientas del autor. | Una pantalla bonita no prueba que se use. Misión A con teclado, formulario fallido y reintento sin pérdida. |
| [28](../dia-28.html) | Recupera trabajo cercano a entrega. | Repetir el recorrido conocido premia memoria. Otra persona recibe la tarea sin guía y registra dónde se perdió. Si no puede, queda un hallazgo. |
| [29](../dia-29.html) | Junta resumen, evidencia y decisión. | Puede terminar sin cambio verificable. Exigir diff mínimo local, caso nuevo, regresión anterior y vuelta atrás ensayada. Admitir POS o TACSA en vez de obligar el regreso al juego. |
| [30](../dia-30.html) | Ajusta el retro al historial disponible. | La lista de cinco pasos no cierra el ciclo. Aplicar una mejora al repo y reintentar un caso reservado. Conservar o retirar la mejora según D30 + siguiente sesión [Matt 3 nov](https://x.com/mattpocockuk/status/2117589185825829324). |

**Ejemplos de reemplazo del botón, sin tocar el original (interpretación)**

- **D11.** En modo lectura clasifica hasta cinco instrucciones del archivo raíz como comprobación posible, puntero, decisión o duplicado. Para una sola indica el archivo que la respalda. No edites, abras PR ni delegues. Detente con la tabla.
- **D19.** En la copia de prueba reproduce únicamente [fallo]. Añade una prueba que falle por [causa]. Aplica la corrección mínima, vuelve a correrla y muestra los dos resultados y el diff. No cambies otros casos ni publiques.
- **D24.** Completa en español qué resultado se comprueba, cómo lo haces hoy, qué datos mínimos requiere, qué acciones quedan fuera, en qué orden trabaja y qué conserva para detectar repetidos. Antes de automatizarlo, procesa una entrada correcta, una duplicada y una incompleta sobre papel.


<a id="fuentes"></a>
## Fe de erratas con evidencia

### Siete destinos que hay que corregir

El texto sí existe en el archivo. En estos siete casos el enlace de X de la unidad revisada apunta a la raíz y la frase está en otra parte del hilo, del mismo autor. La tabla muestra un fragmento de identificación y la URL directa. No encontré aquí una frase demostrablemente de otra persona presentada como propia.

| Dónde | Destino actual | Parte que contiene el fragmento literal y destino correcto |
|---|---|---|
| Empieza 4, voz | [Lauren 28 sep](https://x.com/poteto/status/2104744961904394699) | 2/2 · «just yap for 10 minutes over voice and then ask it to restate the problem and your goals» [Lauren 28 sep](https://x.com/poteto/status/2104745542828122358) |
| Principio 3 | [Matt 1 ago](https://x.com/mattpocockuk/status/2083563195671667176) | 2/11 · «As soon as a new commit arrives, the cache will likely go stale» [Matt 1 ago](https://x.com/mattpocockuk/status/2083565169313980721) |
| Principio 4 | [Matt 1 ago](https://x.com/mattpocockuk/status/2083563195671667176) | 10/11 · «However good a model is, it's always going to have a communication barrier.» [Matt 2 ago](https://x.com/mattpocockuk/status/2083968515388678255) |
| Principio 5 | [Matt 23 ago](https://x.com/mattpocockuk/status/2091434155561107647) | 3/6 · «I agree that AI has largely eaten tactical programming.» [Matt 23 ago](https://x.com/mattpocockuk/status/2091620519376544153) |
| Principio 6 | [Theo 29 ago](https://x.com/theo/status/2093855759532765397) | 2/2 · «Opus 5 seems good until you ship the code» [Theo 30 ago](https://x.com/theo/status/2093944828421935197) |
| Principio 8 | [Matt 29 jul](https://x.com/mattpocockuk/status/2082456028717654525) | 7/7 · «We can think of waterfall as just 'planning at the wrong fidelity'» [Matt 29 jul](https://x.com/mattpocockuk/status/2082546347622674752) |
| Diciembre, nube | [Boris 23 dic](https://x.com/bcherny/status/2135821781680509089) | 3/27 · «About six months ago I switched all my work to running in the cloud and haven't looked back.» [Boris 23 dic](https://x.com/bcherny/status/2135821785723757018) |

**Recuento.** Comparé 245 apariciones, 160 bloques copiables y 48 citas de principios en la guía, más 37 bloques diarios. Hay 190 textos distintos por coincidencia exacta. **237** apariciones coinciden en la parte de al menos un enlace de su tarjeta, figura o día, incluidas las 37 diarias. Las otras son **7** en otra parte del archivo y **1** sin literal en el cuerpo. De los 37 bloques del plan, 30 son idénticos a algún bloque de la guía. Es análisis de texto y enlaces, no una garantía semántica sobre cada párrafo.

**La octava excepción (interpretación).** El [archivo del webhook](../posts/theo/2026-12-24-2136175494228033739.md) incluye una descripción de imagen, no la frase inglesa que se copia. La guía lo avisa. Con el criterio de esta entrega, mostrar solo el fragmento verificable «webhooks for agents are super underrated» [Theo 24 dic](https://x.com/theo/status/2136175494228033739) y una adaptación rotulada. La [respuesta posterior](https://x.com/theo/status/2136608706507018435) relata que Theo pidió saltarse revisión. Eso es contexto de su proyecto, no licencia para aplicarlo al cliente.

**Otras fronteras de atribución (interpretación).**

- [VECTOR](../posts/mattpocockuk/2026-11-20-2123810087361810663.md) nombra las categorías en la descripción. El cuerpo anuncia seis pasos y «Releasing soon. Would you use this?» [Matt 20 nov](https://x.com/mattpocockuk/status/2123810087361810663). No garantiza instalación ni transcribe las seis preguntas. Lo mismo vale para los detalles visuales de rstack [Rasmic 24 nov](https://x.com/Rasmic/status/2125404841325293892) y las máquinas [Rasmic 2 dic](https://x.com/Rasmic/status/2128276510863757348). Conservar enlace al medio y separar claramente resumen de cita.
- La explicación de Auto mode en agosto acompaña un mensaje sobre uso personal [Boris 7 ago](https://x.com/bcherny/status/2085807103382519872). El contexto citado pertenece a otra cuenta. Boris explica personalmente el mecanismo en diciembre, «It uses a second Claude to decide whether or not a tool call should be allowed.» [Boris 23 dic](https://x.com/bcherny/status/2135821787854422273). Añadir esa fuente.
- La tarjeta de compresión de Linear sí distingue medición ajena de resultado local [Dex 22 nov](https://x.com/dexhorthy/status/2124624191563698426). Mantener esa práctica para la meta del 90% de Boris, sus resultados aproximados del 30–40% [Boris 25 dic](https://x.com/bcherny/status/2136639215517786301) y las preferencias de hardware [Rasmic 27 dic](https://x.com/Rasmic/status/2137410238957400519).
- Los descartados de principios atribuyen conclusiones sin enlace inmediato. Las dos rectificaciones que alteran el consejo están en los choques 1 y 4. Respecto a lenguaje compartido, [Rasmic 20 ago](https://x.com/Rasmic/status/2090443959860367844) habla de conocimiento del dominio y [Lauren 8 nov](https://x.com/poteto/status/2119313621188849806) de encontrar vocabulario. Eso no prueba que practiquen el mismo método de Matt. Sí justifica un ejercicio de comunicación.

### Por qué pasa y cómo impedirlo (interpretación)

[`must_contain`](../build_site.py#L22) busca por separado texto e ID en el archivo entero. [`verify_day`](../build_plan.py#L85) reúne cuerpos completos y comprueba pertenencia por separado. Un ID de la primera parte y texto de la décima pueden pasar. También puede coincidir una extracción automática o el interlocutor. En [`principles.py`](../principles.py#L442) la matriz se declara por meses sin exigir una fuente por cada sí.

Para la siguiente versión asignaría a cada cita autor, ID, archivo, parte, fecha de la parte, tipo de contenido y literal. A cada adaptación, objetivo, efecto permitido y fuente de inspiración. Comprobar por sección de texto completo, sin el post citado ni la extracción automática. Separar respuesta del interlocutor con cuidado. Un signo `>` también puede introducir el prompt del propio autor, como en [Lauren 28 sep](https://x.com/poteto/status/2104744961904394699). En ambigüedad, revisar el contexto manualmente.

**Pruebas de aceptación editoriales.** Deben fallar el fragmento de voz con el ID de la primera parte, una pregunta de un tercero atribuida al autor, una transcripción de imagen etiquetada como texto del post y un sí sin fuente. Deben pasar el mismo fragmento con su ID correcto, una cita de artículo propio y una adaptación en español identificada como tal. Dar error si una tarjeta de solo lectura copia instrucciones que abren un PR. Para este último caso revisar el texto completo del portapapeles, no confiar solo en una lista de verbos.

### El calendario de las notas también se puede auditar

En [las notas de extracción](principles-extraction.md) los totales por autor cuadran. Dos distribuciones mensuales difieren al contar archivos por fecha del nombre.

| Autor y unidad | Jul | Ago | Sep | Oct | Nov | Dic | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Boris, notas | 0 | 28 | 32 | 28 | 3 | 26 | 117 |
| Boris, archivos | 0 | 37 | 32 | 33 | 3 | 12 | 117 |
| Dex, notas | 12 | 98 | 55 | 62 | 69 | 67 | 363 |
| Dex, archivos | 13 | 92 | 64 | 59 | 62 | 73 | 363 |

En los seis autores hay **207 partes con fecha diferente a la raíz** y nueve que incluso cambian de mes. Por ejemplo, el [archivo de Theo del 29 de agosto](../posts/theo/2026-08-29-2093855759532765397.md) contiene la respuesta del 30. **(interpretación)** Mostrar por separado archivos, intervenciones y celdas con evidencia. No usar los conteos como encuesta de consenso. [PROGRESO.md](../PROGRESO.md) documenta filtrado automático y contexto faltante.

<a id="producto"></a>
## Cómo construirlo sin convertir el aprendizaje en otra tarea (interpretación)

**Pantalla inicial propuesta**

```text
¿En qué vas a trabajar?    Juego    Sitio    POS    TACSA
¿Cuánto tienes hoy?        15 min   45 min   2 h
Continuar · POS · El servidor cobró, se perdió la respuesta
Tu apuesta pendiente       ¿Reintentar, consultar o cobrar con otro ID?
Última evidencia           El doble toque ya pasa
Siguiente paso             Reinicia entre aceptación y respuesta
[Intentar]  [Una pista]  [Mostrar por qué]  [Cambiar proyecto]
```

Los datos de esa pantalla son ilustrativos. Un ejemplo precargado debe decir que es una demostración. La primera sesión real comienza vacía.

**Qué guardar.** Identificador estable del reto y versión, alias de proyecto, estado, hipótesis, resultado esperado y observado, referencia local opcional a evidencia, tiempo humano, próxima acción. Estados propuestos, pendiente → intentado → bloqueado o demostrado → repetido en otra tarea. Una casilla registra lo que Mario declara haber hecho. Solo mostrar comprobación automática si un ejecutor realmente corrió la prueba y se puede inspeccionar el resultado.

**Qué hace que den ganas de volver.** Cada intento descubre una pista o una carta sorpresa. La primera pista apunta al síntoma, la segunda al archivo y la tercera enseña una solución parcial. Conservar la mejor reproducción corta y celebrar descartar un parche defectuoso. Repetir una misión con un giro distinto después de varias sesiones. Una semana de exámenes no quita progreso. Esta mecánica aprovecha la propuesta de lecciones interactivas de [Matt 9 sep](https://x.com/mattpocockuk/status/2097627767382614520), el juego explicativo de [Boris 25 sep](https://x.com/bcherny/status/2103538666597691552) y la cautela de [Lauren 16 dic](https://x.com/poteto/status/2133398629218210138) sobre volumen como indicador.

**Qué medir en cuatro semanas.** En cada entrega anotar cuántos minutos pasaron hasta ver el primer fallo, si una segunda sesión lo reprodujo, cuántos errores sembrados detectó de los intentados y si Mario explicó una decisión sin el chat. Para diversión, preguntar al cerrar qué reto repetiría por gusto y cuál saltaría. Para utilidad, registrar qué cambió en un repo y quién pudo usarlo. Si suben las casillas pero Mario no puede rehacer una prueba, bajar la dificultad y quitar pasos. Son señales para una persona, sin prometer causalidad ni compararse con el volumen de los autores.

### Orden de construcción y criterio de salida

| Entrega | Mínimo útil | Comprobación |
|---|---|---|
| Primera, 3–5 h | Conservar el sitio estático. Separar citas y pedidos, corregir enlaces y poner la primera misión al inicio. Usar detalles desplegables para las soluciones. | Con JS apagado se leen la misión y todas sus fuentes. En una sesión nueva alguien llega a un resultado observable. |
| Segunda, 4–6 h | Índice único, anterior, siguiente, continuar, bloqueos y guardado local opcional. Exportar e importar JSON versionado. | Recargar y volver al reto correcto. Si no hay almacenamiento, la lección funciona y avisa. Probar importación inválida, reinicio confirmado y dos proyectos con el mismo reto. |
| Tercera, 6–10 h | Las tres rondas de revisión y casos deterministas de POS y recepción en el navegador. Separar datos del reto, respuesta y explicación. | El caso incorrecto que termina en diez pierde. El de dos IDs por el mismo monto gana. Repetir con teclado y pantalla angosta. |
| Cuarta, solo si hubo uso | Cuatro entregas, principios con evidencia desplegable y comparación de dos intentos. | Una persona puede abandonar un reto, retomarlo, demostrarlo en otro proyecto y localizar el post que sustenta la decisión. |

Estimaciones propias para una primera versión, no mediciones. Reutilizaría [el generador de la guía](../build_site.py), [el del plan](../build_plan.py) y [los Markdown diarios](../plan-30-dias/) con campos estructurados, [el script](../app.js) para interacción y el CSS existente. Nada de cuenta, servidor de progreso o repos conectados para empezar. No guardar transcripciones, capturas privadas, secretos ni datos de clientes. Mostrar por defecto una referencia manual sin subir nada. No ejecutar código arbitrario del lector. Los casos de navegador pueden ser funciones propias con entradas fijas.

**Qué pospondría.** Tablas de clasificación, rachas obligatorias, puntos por copiar, catálogo de suscripciones y más resúmenes de tendencias. Si solo hay una tarde de implementación, entregar La esquina imposible, el selector de proyecto, el botón seguro y un siguiente paso. El valor se comprueba observando si Mario vuelve con un fallo propio.

<a id="metodo"></a>
## Qué leí y cómo lo comprobé

- Partí de `6644fdd` en esta rama. Abrí por HTTP la guía y el lector, y cargué el índice y las 30 páginas diarias. Leí el texto extraído del HTML de las 14 secciones, del índice y de cada día, incluidos los textos para copiar, los objetivos, las comprobaciones y las semillas. Revisé navegación y estructura, no hice una inspección visual manual de cada página y dispositivo. Procesé los 31 Markdown del plan y contrasté los 30 cuerpos renderizados con el HTML. Revisé además el lector, CSS, JavaScript, generadores, [README](../README.md), [PROGRESO](../PROGRESO.md) y la [nota de principios](principles-extraction.md). Consulté el arranque y estructura de [HALLAZGOS](../HALLAZGOS.md) como antecedente.
- Recorrí con scripts temporales todos los archivos y contrasté el conjunto de rutas con [INDEX.md](../INDEX.md). Diferencia de rutas, cero. Separé los encabezados de texto completo y las partes por ID. Revisé respuestas, artículos incrustados, hilos entre autores, cambios de postura y objeciones. El corpus local contiene **3,016 archivos y 4,421 IDs propios únicos**. Los enlaces de contexto externos a esos IDs no cuentan como publicaciones propias.
- La propuesta contiene 91 fragmentos literales y enlaza 178 IDs distintos de X. De ellos, 106 no aparecían como destino en los enlaces de la guía y las páginas diarias. Ese conteo es por ID, aunque la guía ya enlazara otra parte del mismo archivo.
- La lectura fue distribuida. Yo leí por lotes los textos de Boris, inspeccioné los cruces y volví a los pasajes relevantes de los seis. Tres asistentes leyeron por lotes los otros cinco autores, uno para Theo, otro para Matt y Rasmic, otro para Lauren y Dex. Las vistas de lectura redujeron metadatos y contexto repetido. No afirmo haber leído personalmente, uno por uno, los 4,421 cuerpos completos.

| Cuenta | Archivos | IDs propios |
|---|---:|---:|
| @mattpocockuk | 412 | 787 |
| @theo | 1,395 | 1,893 |
| @Rasmic | 163 | 178 |
| @poteto | 566 | 893 |
| @bcherny | 117 | 198 |
| @dexhorthy | 363 | 472 |
| **Total** | **3,016** | **4,421** |

- Para reproducir el control, abrir cada Markdown, relacionar en orden los IDs guardados con sus bloques de texto completo, detener cada bloque antes de post citado o extracción automática y buscar el literal exacto sin normalizar la puntuación. Para la guía tomé los elementos `pre` y `blockquote` y los enlaces de su figura o tarjeta. Para el plan, los del día. Si no coincidía, busqué el literal en las otras partes del archivo. También comprobé los destinos internos del sitio y la existencia de los archivos enlazados. Revisé por separado los autores y fragmentos literales de esta propuesta contra su ID.
- Ejecuté el reto de inventario con Node. La variante defectuosa pasó el total final y falló en el segundo valor del historial. La corrección pasó el lote original y la variante de dos recepciones válidas por cuatro más una de tres para revisión. Es una demostración sintética. No ejecuté los prompts contra proyectos reales ni medí resultados de aprendizaje.
- La fuente de verdad fue el archivo local hasta el 29 de diciembre de 2026. No abrí material audiovisual ni consulté X en vivo. Los enlaces identifican el post archivado, sin garantizar disponibilidad actual. No comprobé vigencia comercial, disponibilidad actual de comandos ni resultados que los autores reportan sobre sus sistemas. No modifiqué el sitio, los posts ni la rama principal.
