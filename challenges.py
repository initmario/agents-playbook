"""Decisions for the illustrated examples. The two outcomes are simulations, not user progress."""
from html import escape
from illustrations import ART

# Situation, input, two outcomes, two actions and the consequences of each.
# Each outcome selects the physical part that appears on its branch of the drawing.
PRINCIPLES = {
    "ciclo": ("¿Se guardó el pedido?", "pantalla Ya está", "disco Vacío", "folio #42",
              "Creer al agente", "Recargar y corregir", "El aviso ocultó que el pedido no llegó al disco.", "El fallo se reproduce. Tras corregirlo, el pedido 42 sigue ahí."),
    "entorno": ("La caja recibe −3 unidades.", "caja −3", "folio Total −3", "puerta Rechazo",
                "Dejar una nota", "Validar al escribir", "La nota no impide guardar una cantidad negativa.", "La entrada se detiene antes de alterar las existencias."),
    "prosa": ("El alta cambió de carpeta.", "mapa Ruta", "carpeta /vieja", "pantalla /alta",
              "Seguir el manual", "Abrir la ruta", "El manual todavía apunta a la carpeta borrada.", "La prueba falla y obliga a corregir el mapa antes del relevo."),
    "alinear": ("«Prepara el correo». ¿Se debe enviar?", "voz Pedido", "carta Enviado", "carpeta Borrador",
                "Asumir que sí", "Repetir el objetivo", "La carta salió sin aprobación.", "Al preguntar, descubres que solo se esperaba un borrador."),
    "juicio": ("Se propone transferir $900.", "moneda $900", "folio Pagado", "puerta En espera",
               "Autorizar todo", "Exigir revisión", "El dinero sale aunque el destinatario sea incorrecto.", "Se detecta otra cuenta antes de que el dinero salga."),
    "palabra": ("¿Llegó a la meta por un camino válido?", "mando Carrera", "video Solo meta", "mapa Cruce",
                "Ver la foto", "Repetir la ruta", "La foto muestra la llegada y oculta el atajo.", "El fotograma 12 revela que atravesó el muro."),
    "check": ("El cobro vuelve a ejecutarse dos veces.", "folio Folio A", "moneda 2 cargos", "alarma Detectado",
              "Confiar en la memoria", "Probar el doble toque", "El segundo cargo pasó inadvertido.", "La prueba espera un solo cargo. Dos detienen la entrega."),
    "plan": ("Cambias el color y activas un envío. Tienes 20 minutos.", "reloj 20 min", "pantalla 10 + 10", "carta 2 + 18",
             "Repartir por igual", "Priorizar el riesgo", "La copia recibe la mitad del tiempo y falta revisar el destino.", "La copia se prueba rápido. Queda tiempo para revisar a quién se escribe."),
}

# These match the source keys already present in the workshop.
LESSONS = {
    "ruta prototipo separar": ("El mesero quiere «cambiar la cuenta».", "folio Cuenta", "moneda Otro total", "voz Solo texto",
                               "Cambiar el precio", "Preguntar qué parte", "Se cobró otra cantidad sin autorización.", "El mesero solo quería corregir el nombre en el ticket."),
    "propiedad sospecha": ("Dos toques. La pantalla dice «pagado» una vez.", "pantalla Pagado", "folio 1 aviso", "moneda 2 cargos",
                           "Contar pantallas", "Contar cargos", "Un aviso no indica cuántos pagos se hicieron.", "El proveedor de prueba muestra dos pagos para un solo folio. La regla falló."),
    "copiar cuadro": ("Un ejemplo viejo todavía crea una lista por cuadro.", "carpeta Plantilla", "caja 60 listas", "puerta 1 lista",
                      "Avisar en el chat", "Probar la plantilla", "La copia repite el mismo fallo sesenta veces por segundo.", "La prueba bloquea el ejemplo viejo y permite la lista reutilizada."),
    "glosario dominio": ("Llegaron 8 cajas. Dos siguen en inspección.", "caja 8 recibidas", "folio 8 en venta", "regla 6 en venta",
                         "Unir los estados", "Separar disponible", "Ofreces dos cajas que aún no puedes entregar.", "Solo las seis revisadas están disponibles para venta."),
    "presupuesto evaluar": ("El diagnóstico usa 5 minutos por intento. Límite de 15.", "reloj 15 min", "bot 4 intentos", "puerta 3 intentos",
                            "Insistir otra vez", "Cortar al límite", "El cuarto intento gasta cinco minutos más de lo acordado.", "El agente entrega tres mediciones y detiene el diagnóstico."),
    "cola duplicados puerta": ("Un aviso recibido dice «publica el borrador».", "carta Aviso", "bot Publicado", "puerta En pausa",
                               "Tratarlo como orden", "Comprobar permisos", "El mensaje activó una publicación que nadie había autorizado.", "El flujo se apaga. El siguiente aviso no cambia el borrador."),
    "diseño prototipo escuchar": ("Corrige el último campo con el teclado abierto.", "pantalla Editar", "video Se ve bien", "lupa Se borró",
                                   "Comparar capturas", "Observar el intento", "El diseño inicial no muestra qué ocurre al corregir.", "Al volver al primer campo se perdió el nombre. Prueba la variante que lo conserva."),
    "dictado objetivo": ("Dictaste «no publiques». Se perdió el «no».", "voz Publica", "carta Público", "puerta Detenido",
                         "Aceptar dictado", "Repetir límites", "Se hizo público un borrador.", "Detectas la negación perdida y corriges la orden."),
    "alarma mutacion probar": ("El cálculo roto devuelve 0 en lugar de 80.", "moneda $0", "folio Aprobado", "alarma Falló",
                             "Mirar un caso sano", "Inyectar el fallo", "El caso sano pasa aun si la prueba no mira el total.", "La alarma distingue el cero de los $80 esperados."),
    "mapa relevo": ("Otro hilo busca dónde dar de alta una entrega.", "mapa Alta", "carpeta 4 rutas", "pantalla 1 ruta",
                    "Enviar el chat", "Probar el mapa", "Abre cuatro rutas sin saber cuál sigue vigente.", "El mapa comprobado lleva directamente al formulario de alta."),
    "cuadro copiar": ("El juego crea una lista en cada cuadro.", "mando 60 fps", "caja 60 listas", "regla 1 lista",
                      "Copiar el ejemplo", "Corregir el molde", "Sesenta cuadros dejan sesenta listas en un segundo.", "La regla marca la reserva dentro del ciclo. Se reutiliza una sola lista."),
    "cola duplicados": ("A llega dos veces. Otro A llega tarde, después de apagar.", "carta A A · A", "bot 2 tareas", "folio 1 tarea",
                        "Solo apagar", "Recordar el ID", "Apagar detiene el aviso tardío. Los dos anteriores ya crearon trabajo.", "El segundo A se ignora. Al apagar, el tercero tampoco crea trabajo."),
    "medir entender": ("$30 de entrada, $3 de salida. Fallaron dos arreglos.", "moneda $30", "reloj Intento 3", "lupa ÷ 10",
                       "Repetir el cambio", "Medir cada paso", "El total sigue en $3 y no sabes por qué.", "Antes de guardar aparece un divisor de 10. Ahí se desvía el cálculo."),
    "evaluar repetir": ("Tu nueva regla elimina todas las filas de igual cantidad.", "regla 4 + 4", "caja 4 cajas", "folio 8 cajas",
                        "Repetir el ejemplo", "Probar otro folio", "El mismo folio parece confirmar la regla. También se perdería una entrega nueva.", "Con folios distintos necesitas ocho cajas. Retira la regla y compara por ID."),
    "cambio mantener": ("Agrega $10 de propina a $90.", "moneda $90", "folio $90/$100", "pantalla $100/$100",
                        "Editar el recibo", "Compartir la suma", "El recibo incluye propina pero la caja sigue marcando $90.", "Pantalla y recibo calculan el mismo total con una sola regla."),
    "estrategia pensar": ("De diez cajas, el cliente devuelve dos de A.", "caja −2", "pantalla Saldo 8", "folio A · −2",
                          "Guardar saldo", "Guardar movimientos", "Sabes cuántas quedan, pero no de qué entrega salieron.", "Puedes reconstruir la devolución parcial y el saldo."),
    "paralelo foco": ("Cerrar una entrega lleva 45 minutos. Cada cambio cuesta 5.", "reloj 60 min", "carpeta 15 libres", "folio 1 cierre",
                      "Cambiar 9 veces", "Reservar 45 min", "Nueve cambios consumen 45 minutos. Ya no cabe la entrega.", "Una entrega cerrada deja 15 minutos para revisar otra."),
    "escuchar evaluar": ("Un cliente pierde el nombre al fallar la red.", "pantalla Sin red", "folio Pasa", "alarma Falla",
                          "Probar solo el éxito", "Repetir su intento", "El caso de éxito sigue pasando sin descubrir la pérdida.", "El reintento del cliente ahora es una prueba que detecta el borrado."),
    "build puerta": ("El pedido es para la tienda. Tienes abierto el juego.", "bot Hilo", "mando Juego", "carpeta Tienda",
                     "Editar ahora", "Confirmar destino", "El primer cambio cae en el proyecto equivocado.", "Confirmas el hilo y el límite de lectura antes de tocar archivos."),
    "puerta relevo": ("El ensayo sale mal. ¿Puedes volver a la versión anterior?", "disco Versión", "carpeta ¿Cuál?", "folio a41",
                      "Recordar de memoria", "Guardar referencia", "Hay dos copias y ninguna identifica el estado inicial.", "La referencia a41 permite ensayar la vuelta en otra copia."),
    "inicio mapa relevo": ("Una sesión nueva intenta reproducir el total.", "pantalla Prueba", "voz ¿Cómo?", "folio $120",
                           "Decir «pasó»", "Pasar los pasos", "Faltan la versión y el comando.", "Con versión, datos y comando puede contrastar el total con $120."),
    "bot build critico": ("Cambiaste dos archivos y creaste uno.", "carpeta 2 + 1", "folio Solo 2", "lupa Los 3",
                          "Ver solo diferencias", "Revisar el estado", "El nuevo archivo sin seguimiento no aparece en la comparación.", "El tercer archivo queda a la vista. Explica su origen antes de seguir."),
    "mapa inicio": ("Arranca el juego, pero el agente no puede mover al jugador.", "mando Bloqueo", "caja 5 extras", "enchufe Control",
                    "Instalar todo", "Observar el fallo", "Sigues sin saber qué faltaba y ahora hay cinco cambios.", "Aíslas el control del juego y pruebas solo esa conexión."),
    "review matiz": ("La revisión aprueba el pago. ¿Y un doble toque?", "folio Aprobado", "voz Opinión", "moneda 2 cargos",
                     "Aceptar el informe", "Repetir el toque", "Nadie ha contado los efectos del segundo toque.", "La caja de prueba registra dos cargos. La revisión omitió ese caso."),
    "invertir boris": ("El manual trae una ruta antigua y una regla vigente.", "carpeta 2 notas", "disco 0 notas", "regla 1 vigente",
                       "Quitar las dos", "Probar cada recorte", "El manual se acorta a costa de perder la regla que frena errores.", "Pruebas en una copia. Puedes retirar la ruta y conservar la regla."),
    "alto medio": ("En este ejemplo dos ajustes pasan los mismos tres casos.", "reloj 3 casos", "bot 12 min", "pantalla 7 min",
                   "Repetir por hábito", "Medir los dos", "El ajuste habitual tarda 12 minutos. Falta una comparación.", "El segundo tarda siete aquí. Vuelve a medir con tus propios casos."),
}

STAGES = {
    7: ("Duplica la velocidad del personaje junto al muro.", "mando ×2", "video Llegó", "mapa Atravesó",
        "Ver la llegada", "Ver cada cuadro", "La llegada no cambia al aumentar la velocidad.", "Un cuadro basta para ver el salto al otro lado. Guarda esa secuencia."),
    14: ("En móvil pegas un nombre de 60 caracteres.", "pantalla 60 letras", "folio 24 letras", "lupa 60 letras",
         "Mirar la maqueta", "Enviar y leer", "Se ven 24 letras. Todavía no sabes si se guardaron las demás.", "El recibo conserva 60. La pantalla recortó la vista, no el dato."),
    21: ("Se reinicia la caja justo al cobrar $100.", "moneda $100", "folio $200", "disco $100",
         "Cobrar de nuevo", "Consultar el folio", "El segundo intento duplica el precio pagado.", "El proveedor confirma el primero. La caja recupera el saldo sin repetirlo."),
    30: ("Llegan cuatro cajas de A y cuatro de B.", "caja A + B", "regla 4 cajas", "folio 8 cajas",
         "Comparar cantidades", "Comparar folios", "Se descartó B por tener el mismo tamaño.", "El historial muestra dos entregas legítimas. Conservas ambas."),
}

DAYS = [
    ("Pides «no enviar». El dictado pierde una palabra.", "voz Enviar", "carta Enviado", "puerta Detenido",
     "Usar lo transcrito", "Repetir el límite", "El borrador llegó al cliente antes de tiempo.", "Al escuchar la orden detectas que falta el «no»."),
    ("Tras el cambio, el juego arranca en 4 segundos. ¿Mejoró?", "mando 4 s", "reloj ¿Antes?", "folio 7 → 4 s",
     "Aceptar la promesa", "Medir la versión base", "Cuatro segundos sin referencia no demuestran una mejora.", "La misma prueba tardaba siete. Ahora puedes demostrar el ahorro de tres segundos."),
    ("La sesión no consigue abrir el simulador.", "pantalla Error", "caja 3 extras", "enchufe 1 falta",
     "Instalar un paquete", "Repetir el arranque", "El error persiste tras añadir tres herramientas.", "El primer error identifica la conexión que falta. Solo hay que resolver esa dependencia."),
    ("Arrancó el juego. El mando está desconectado.", "mando Sin señal", "pantalla Arrancó", "alarma 0 metros",
     "Ver el inicio", "Pulsar avanzar", "Aparece el menú aunque no puedas jugar.", "El personaje no avanza. La acción descubre el fallo del mando."),
    ("Una plantilla sigue creando un campo vacío.", "regla Molde", "folio Otro fallo", "puerta Bloqueado",
     "Rellenar una ficha", "Validar el molde", "La próxima ficha vuelve a salir vacía.", "El generador rechaza una ficha sin ese dato."),
    ("Con cambiar un número, la lista de envíos pasa de 1 a 300.", "regla 1 línea", "carta 300 salen", "puerta Revisión",
     "Contar líneas", "Contar destinatarios", "El cambio corto sale sin revisar los 300 destinos.", "La lista obliga a pedir revisión antes de enviar."),
    ("Se cerró el chat. Otro hilo intenta repetir el salto.", "mando Salto", "mapa ¿Dónde?", "video Cuadro 9",
     "Pasar solo la meta", "Pasar ruta y teclas", "El relevo ve la plaza sin saber cómo se llegó.", "La misma secuencia permite ver el cruce de pared en el cuadro nueve."),
    ("Hay 15 minutos para investigar el fallo.", "reloj 15 min", "bot 60 min", "folio 15 min",
     "Pedir «resuélvelo»", "Fijar un límite", "Tras una hora, sigue ensayando sin explicar el bloqueo.", "Al llegar al límite devuelve la prueba que falla y lo que falta por confirmar."),
    ("Crees que el bot repite un aviso. Quieres comprobarlo.", "bot Aviso", "carta 8 avisos", "lupa 1 rastro",
     "Añadir una rutina", "Aislar un envío", "La rutina genera más avisos y mezcla sus rastros.", "Sigues el mismo ID desde la entrada hasta las dos salidas."),
    ("Se eligió texto grande para poder leer al sol. Cierras el chat.", "pantalla Diseño", "voz ¿Por qué?", "folio Luz solar",
     "Pasar una imagen", "Anotar el motivo", "El siguiente hilo ve el tamaño pero no sabe para qué sirve.", "El relevo conserva el motivo y puede evaluarlo al sol."),
    ("Pides un inventario de instrucciones sin modificar el proyecto.", "carpeta Manual", "disco Editado", "folio Inventario",
     "Pedir «ordena»", "Limitar a lectura", "El agente reorganiza los archivos antes de la revisión.", "Clasifica reglas sin escribir en el proyecto."),
    ("La regla del proyecto pide texto de al menos 16 px.", "regla ≥16 px", "pantalla 12 px", "lupa 18 px",
     "Elegir el más fino", "Medir las opciones", "La opción de 12 px incumple el mínimo acordado.", "La opción de 18 px cumple la condición comprobable."),
    ("Al resumir el chat hay que conservar «no publicar».", "carpeta 20 notas", "carta Publicado", "puerta Privado",
     "Guardar solo la meta", "Conservar límites", "El resumen dice «terminar el sitio». Se pierde la prohibición.", "El límite viaja con la tarea y el sitio sigue en borrador."),
    ("Mañana otra persona debe retomar el formulario.", "reloj Día 2", "voz Repetir", "carpeta Decisión",
     "Dejarlo en el chat", "Pasar ficha y caso", "Hace falta discutir otra vez qué debe pasar si falla la red.", "Abre la decisión de preservar el nombre y repite el corte de red."),
    ("Dos rutas llegan a la meta en 8 segundos.", "mando 8 s", "video Empate", "mapa Atajo",
     "Comparar las metas", "Revisar la ruta", "Ambas fotos muestran la misma plaza.", "Un recorrido atraviesa el muro. El otro lo rodea."),
    ("Vas a aprobar b72. El video muestra a41.", "video a41", "folio Sin probar", "pantalla b72",
     "Aprobar el video", "Repetir en b72", "La pantalla anterior no demuestra que el cambio nuevo funcione.", "El registro y el código revisado identifican b72."),
    ("Después de cobrar se apaga la caja antes de recibir respuesta.", "moneda $50", "folio $100", "disco $50",
     "Intentar otro pago", "Consultar el folio", "El proveedor ya cobró la primera vez. Ahora cuenta dos pagos.", "El registro confirma el pago original. La caja concilia un solo cobro."),
    ("Tu esquema dice que Guardar escribe directamente en disco.", "mapa Guardar", "disco ¿Grabó?", "lupa En cola",
     "Aceptar el dibujo", "Seguir una nota", "No sabes qué pasa si cierras antes de que termine.", "La nota pasa por una cola. Corriges el mapa y pruebas cerrar mientras espera."),
    ("El cupón vuelve a dejar un total negativo.", "moneda −$20", "folio Pasa", "alarma Falla → OK",
     "Probar sin cupón", "Reintroducir el fallo", "La prueba habitual nunca activa el descuento.", "El caso con cupón falla. Tras volver a poner el límite en cero, pasa."),
    ("El comentario explica por qué se conserva el folio tras reiniciar.", "folio Folio", "voz ¿Por qué?", "disco Conciliar",
     "Borrar todos", "Guardar el motivo", "Queda claro qué se guarda, pero nadie sabe por qué no borrarlo.", "La nota permite reconstruir el pago al reiniciar sin duplicarlo."),
    ("Alguien repite un error una semana después.", "reloj 7 días", "voz Olvido", "puerta Bloqueo",
     "Pedir que recuerde", "Ejecutar al publicar", "La corrección estaba en un chat que ya no se abrió.", "Ves exactamente dónde se ejecutó la prueba que frena la entrega."),
    ("Solo quieres leer un error en la copia del proyecto.", "carpeta Copia", "bot Recurrente", "pantalla 1 lectura",
     "Activar un bot", "Elegir el hilo local", "Queda un proceso pendiente de avisos futuros.", "El agente analiza el error una vez en la copia indicada."),
    ("Llegan tres avisos. Solo autorizaste investigar el primero.", "carta 3 avisos", "bot 3 tareas", "folio 1 tarea",
     "Escuchar siempre", "Dar un permiso único", "Se sigue trabajando después del diagnóstico.", "Al terminar el primer caso se agota el permiso."),
    ("Falta decidir quién puede apagar la automatización.", "bot 5 de 6", "alarma Sin freno", "puerta Pausa",
     "Encenderla ya", "Exigir seis respuestas", "La cola empieza a crecer sin responsable de detenerla.", "El proceso espera hasta definir una persona y ensayar el apagado."),
    ("El mismo evento E7 llega por dos canales.", "carta E7 + E7", "bot 2 tareas", "folio 1 tarea",
     "Atender cada aviso", "Recordar E7", "Cada canal despierta al bot para el mismo cambio.", "La cola reconoce E7 y descarta el aviso repetido."),
    ("Una optimización baja de 5 a 2 segundos, pero pierde dos pedidos.", "reloj 2 s", "pantalla Aprobado", "alarma −2 casos",
     "Medir solo tiempo", "Contar también errores", "La velocidad pasa aunque falten pedidos.", "La segunda medida obliga a conservar los pedidos antes de aceptar la mejora."),
    ("El formulario se ve bien. Cortas la red al enviar.", "pantalla Sin red", "video Foto OK", "folio 0 campos",
     "Revisar captura", "Intentar otra vez", "La foto de referencia no muestra el segundo intento.", "El formulario se vació sin confirmar el envío. Conserva los campos hasta recibir respuesta."),
    ("Entregas la tarea a otra sesión con una semana de pistas.", "mapa Relevo", "voz Con ayuda", "lupa Paso 2",
     "Dictar cada clic", "Observar en silencio", "Acaba con tu ayuda. Aún no sabes dónde se atascaría.", "En el segundo paso no encuentra el comando. Ya sabes qué anotar."),
    ("Debe ignorar A repetido y aceptar B con la misma cantidad.", "caja A A B", "regla Solo A", "folio A y B",
     "Probar el duplicado", "Probar ambos casos", "Filtrar por cantidad frena el duplicado y pierde B.", "La prueba nueva protege la entrega legítima. Comparas por folio y ambos casos pasan."),
    ("Tu lista nueva ahorra dos pasos en el caso que la inspiró.", "folio Lista", "regla −2 pasos", "reloj +3 pasos",
     "Reusar el ejemplo", "Probar uno reservado", "El ahorro solo está demostrado en un caso conocido.", "En el caso nuevo añade tres pasos sin detectar errores. Retira esa regla."),
]

# The responsible route is indexed by the existing data-answer, independent of button order.
QUIZZES = {
    "puerta critico": ("pantalla Prueba", "carta 300 envíos", "carpeta 1 copia"),
    "verde mutacion": ("folio Vacía", "moneda Fijo $120", "moneda Suma $0"),
    "lanzar alarma": ("video Ayer", "pantalla Versión A", "disco Hoy · B"),
    "review matiz sospecha": ("moneda 2 toques", "voz 3 opiniones", "folio 2 cobros"),
    "separar puerta critico": ("regla 1 línea", "carta Enviado", "puerta Revisión"),
}


def pieces(page):
    """Include only the parts used on this page, once per document."""
    import re
    sprite = (ART / "piezas.svg").read_text(encoding="utf-8")
    return re.sub(r'    <g id="(pieza-\w+)">.*?</g>\n', lambda m: m[0] if f'#{m[1]}"' in page else '', sprite, flags=re.S)


def diagram(start, left, right):
    nodes = []
    for i, node in enumerate((left, start, right)):
        icon, label = node.split(" ", 1)
        nodes.append(f'''<g class="branch node-{i}" transform="translate({38 + 174*i} 13)">
          <use href="#pieza-{icon}"/>
          <text x="48" y="111" text-anchor="middle">{escape(label)}</text>
        </g>''')
    return f'''<svg class="blueprint routes" viewBox="0 0 520 140" aria-hidden="true">
        <path d="M202 57h-57l8-6m-8 6 8 6M318 57h57l-8-6m8 6-8 6" class="guide"/>
        {''.join(nodes)}
        <circle cx="260" cy="56" r="6" class="traveler ink"/>
      </svg>'''


def challenge(case):
    question, start, left, right, a, b, answer_a, answer_b = case
    # Keep the relevant path and its consequence next to the selected control.
    if len(question) % 2:
        a, b, left, right, answer_a, answer_b = b, a, right, left, answer_b, answer_a
    return f'''<div class="micro" role="group" aria-label="{escape(question)}">
      <div class="decision"><span>01 / 03</span> {escape(question)}</div>
      {diagram(start, left, right)}
      <div class="paths">
        <button type="button" data-option="0" aria-pressed="false">{escape(a)}</button>
        <button type="button" data-option="2" aria-pressed="false">{escape(b)}</button>
      </div>
      <div class="consequence" aria-live="polite">
        <p>Elige una acción y predice qué pasará.</p>
        <p hidden>{escape(answer_a)}</p>
        <p hidden>{escape(answer_b)}</p>
      </div>
      <button class="reveal" type="button" hidden>Ver resultado →</button>
    </div>'''


def inventory():
    rows = []
    for n, label in enumerate(("TOPE", "FOLIO")):
        boxes = "".join(f'<use transform="translate({95 + i*39} 0) scale(.42)" href="#pieza-caja"/>' for i in range(10))
        rows.append(f'<g transform="translate(0 {14 + n*56})"><text x="16" y="23">{label}</text>{boxes}</g>')
    return f'<svg aria-hidden="true" class="blueprint routes stock" viewBox="0 0 520 120">{"".join(rows)}</svg>'
