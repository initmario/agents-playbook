"""Static missions, editorial exercises and their original sources."""

from challenges import challenge, diagram, inventory, LESSONS, QUIZZES
from illustrations import simulator
from html import escape

from sources import source, sources_html

REFS = {
    "inicio": source("poteto", "2026-09-11-2098634643323142286.md", "2098637947021205856"),
    "alarma": source("mattpocockuk", "2026-09-18-2100928387753635892.md", "2100962855033950546"),
    "mutacion": source("poteto", "2026-12-07-2130046873268334977.md", "2130046873268334977"),
    "verde": source("mattpocockuk", "2026-09-17-2100521948786667822.md", "2100574289393004839"),
    "review": source("bcherny", "2026-10-16-2111158313463525518.md", "2111158313463525518"),
    "matiz": source("poteto", "2026-11-02-2117437607940681849.md", "2117440753551204735"),
    "cambio": source("dexhorthy", "2026-10-11-2109369675268395316.md", "2109369675268395316"),
    "mantener": source("poteto", "2026-10-11-2109356992032817621.md", "2109384476707168646"),
    "puerta": source("mattpocockuk", "2026-11-04-2117980688058343700.md", "2117980688058343700"),
    "critico": source("poteto", "2026-08-29-2093624029504745541.md", "2093624029504745541"),
    "invertir": source("bcherny", "2026-09-10-2098217571153838124.md", "2098217573276131577"),
    "build": source("theo", "2026-12-08-2130472508730290401.md", "2130472508730290401"),
    "separar": source("mattpocockuk", "2026-10-08-2108216899439894574.md", "2108298232900264020"),
    "intuicion": source("mattpocockuk", "2026-10-18-2111708560715292675.md", "2111735803680584096"),
    "restriccion": source("Rasmic", "2026-12-27-2137066577992524117.md", "2137066577992524117"),
    "transicion": source("dexhorthy", "2026-11-04-2118034430543417382.md", "2118034430543417382"),
    "glosario": source("mattpocockuk", "2026-10-05-2107062474914550098.md", "2107062474914550098"),
    "copiar": source("poteto", "2026-08-27-2093036427047227703.md", "2093108757299638301"),
    "cuadro": source("poteto", "2026-11-01-2117004709198475365.md", "2117043478140276847"),
    "dictado": source("theo", "2026-09-13-2099287491039899889.md", "2099289935908127050"),
    "cola": source("poteto", "2026-10-06-2107510472601985336.md", "2107513933838065821"),
    "duplicados": source("theo", "2026-10-20-2112741450232508471.md", "2112741450232508471"),
    "repetir": source("mattpocockuk", "2026-11-03-2117588845864575397.md", "2117589185825829324"),
    "medio": source("theo", "2026-12-24-2136019536705200493.md", "2136019536705200493"),
    "alto": source("theo", "2026-12-21-2135155756668477687.md", "2135155756668477687"),
    "medir": source("theo", "2026-12-23-2135899342976512427.md", "2135899342976512427"),
    "entender": source("dexhorthy", "2026-12-23-2135910565717700745.md", "2135910565717700745"),
    "paralelo": source("poteto", "2026-09-24-2103252563999232092.md", "2103252563999232092"),
    "estrategia": source("mattpocockuk", "2026-10-07-2107864881508540874.md", "2107864881508540874"),
    "pensar": source("mattpocockuk", "2026-10-12-2109589900706083024.md", "2109624381949497485"),
    "propiedad": source("dexhorthy", "2026-12-11-2131513305072341432.md", "2131513305072341432"),
    "dominio": source("mattpocockuk", "2026-11-11-2120503390333768170.md", "2120503390333768170"),
    "sospecha": source("bcherny", "2026-09-22-2102543349102338309.md", "2102898067133595992"),
    "probar": source("bcherny", "2026-12-25-2136639215517786301.md", "2136639215517786301"),
    "prototipo": source("mattpocockuk", "2026-10-08-2108216899439894574.md", "2108263627476303972"),
    "presupuesto": source("theo", "2026-12-24-2136193752117252340.md", "2136193752117252340"),
    "escuchar": source("mattpocockuk", "2026-10-01-2105563604384915639.md", "2105573381265301884"),
    "evaluar": source("dexhorthy", "2026-10-23-2113777513675801074.md", "2113777513675801074"),
    "auto": source("bcherny", "2026-12-23-2135821781680509089.md", "2135821787854422273"),
    "mapa": source("poteto", "2026-07-30-2082874054483255805.md", "2082874054483255805"),
    "diseño": source("Rasmic", "2026-12-06-2129614689327816756.md", "2129614689327816756"),
    "objetivo": source("poteto", "2026-09-28-2104744961904394699.md", "2104744961904394699"),
    "quiz": source("mattpocockuk", "2026-11-05-2118313863917564136.md", "2118313863917564136"),
    "relevo": source("dexhorthy", "2026-10-05-2107211004132368843.md", "2107211004132368843"),
    "ruta": source("mattpocockuk", "2026-10-08-2108216899439894574.md", "2108216899439894574"),
    "boris": source("bcherny", "2026-12-23-2135821781680509089.md", "2135852965693190250"),
    "foco": source("dexhorthy", "2026-10-01-2105698983142449180.md", "2105698983142449180"),
    "bot": source("theo", "2026-12-29-2137803098911539676.md", "2137803098911539676"),
    "lanzar": source("Rasmic", "2026-12-02-2128351848272728276.md", "2128351848272728276"),
    "muestra": source("poteto", "2026-12-03-2128593148456898836.md", "2128595523787431957"),
    "ahorro": source("dexhorthy", "2026-10-27-2115115507183685850.md", "2115115507183685850"),
}


def refs(keys):
    return sources_html([REFS[k] for k in keys.split()])


def illustration(idea, contrast, interaction):
    return f'<!-- ilustracion: {idea}. Sin la práctica, {contrast}. Interacción sugerida, {interaction}. -->'


def request(text):
    return f'''<div class="prompt"><div class="prompt-bar"><span>Para el chat · (interpretación)</span>
    <button class="copy" type="button" data-copy>Copiar pedido</button></div><pre>{escape(text)}</pre></div>'''


PROJECTS = dict(juego="Tapachula 3D", sitio="Sitio de cliente", pos="POS del restaurante", tacsa="TACSA")


def picker():
    options = "".join(f'<option value="{k}">{label}</option>' for k, label in PROJECTS.items())
    return f'<label hidden data-picker>Proyecto <select data-project>{options}</select></label>'


def journal(key):
    return f'''<form class="journal card" data-log="{key}" hidden>
    <h3>Mi bitácora · <span data-name></span></h3>
    <p class="note">Solo en este navegador. Usa referencias sin datos privados. Tú evalúas la prueba.</p>
    <label>Evidencia o bloqueo <input name="proof" maxlength="300" required placeholder="Ej. La segunda entrada sumó 8 en vez de 4"></label>
    <label>Siguiente paso <input name="next" maxlength="200" required placeholder="Ej. Repetir con dos folios distintos"></label>
    <label>Resultado <select name="state"><option>En curso</option><option>Bloqueado</option><option>Demostrado</option></select></label>
    <button>Guardar avance</button> <output aria-live="polite"></output></form>'''


MISSIONS = {
    "juego": (
        "La esquina imposible", "Llegaste a la plaza de Tapachula. ¿Cómo sabes que el personaje dio la vuelta y no atravesó la pared?",
        "la foto final oculta el atajo. Con ella, la ruta revela el cruce", "desliza el tiempo para comparar las dos trayectorias",
        "Sal desde la misma calle. Graba cómo rozas la esquina y cómo pasas por el centro. Anota teclas y cámara.",
        "Una captura solo enseña dónde acabaste. Busca el primer cuadro donde el personaje ocupa el muro.",
        "llegar a la plaza rodeando la pared. Rastrea desde las teclas hasta la posición del personaje",
        "En una copia, desactiva la colisión de esa esquina. Tu prueba debe detectar el cruce y permitir la vuelta normal. Restaura la colisión y repite.",
        "Cambia los cuadros por segundo y entra desde la otra calle. Guarda la primera posición que cambió.",
        "cuadro mutacion alarma"),
    "sitio": (
        "El formulario que olvida", "Tu cliente ve un mensaje de éxito. ¿Qué le costó mandar la solicitud al segundo intento?",
        "la falla vacía el formulario. Con ella, se conserva lo escrito", "activa una falla y reintenta solo con teclado",
        "Llena el formulario con datos ficticios y simula un error de red local. Cuenta cuántos campos tienes que volver a llenar.",
        "Mira el foco del teclado y el contenido de los campos justo después del error.",
        "reintentar un formulario sin perder los datos. Ubica dónde se borran los campos y cómo simular un envío fallido",
        "Compara dos versiones a 360 px. Con teclado, provoca un error y reintenta. Debe quedar una sola solicitud simulada y ningún campo por recapturar.",
        "Pide a otra persona que use un nombre largo sin darle pistas. Anota el primer tropiezo y cambia una sola cosa.",
        "diseño escuchar prototipo"),
    "pos": (
        "Caja cerrada", "La caja perdió la señal tras cobrar $180. ¿El ticket pendiente te da permiso de volver a cobrar?",
        "el reintento duplica el cargo. Con ella, consultas el folio", "corta la señal después de aceptar y elige cómo recuperar el resultado",
        "En un proveedor falso, registra el cobro A y pierde la respuesta. Anota lo que saben la caja y el proveedor por separado.",
        "Pendiente significa que falta información. Pregunta por A antes de repetir la operación.",
        "conciliar un cobro simulado de $180 sin duplicarlo. Rastrea el folio A desde el botón hasta el registro de efectos",
        "Simula doble toque y respuesta perdida. Consulta A. Exige un solo cargo de 18,000 centavos y una cuenta pagada. Si el proveedor rechaza A debe haber cero cargos.",
        "Reinicia la caja antes de consultar A. Demuestra que se conserva el folio. Nunca uses una pasarela real en este reto.",
        "propiedad sospecha puerta"),
    "tacsa": (
        "La entrega fantasma", "El almacén espera diez cajas y la pantalla dice diez. ¿Podrías haber contado una entrega dos veces?",
        "el tope esconde el duplicado. Con ella, cada folio deja rastro", "avanza fila por fila y predice el saldo",
        "En papel, registra R1 de 4 cajas, R1 de 4 otra vez, R2 de 6 y R1 de 5. Para el ejercicio cada folio identifica una sola entrega.",
        "Al repetir R1 deben seguir siendo cuatro. Si cambia la cantidad con el mismo folio, separa el conflicto para revisión.",
        "reproducir una recepción repetida en un almacén ficticio. Ubica cómo se identifica cada entrada y dónde se actualiza el saldo",
        "Reproduce el lote localmente. Espera 4, 4, 10, 10 y un conflicto al final. Compara con el simulador de la Mesa de revisión.",
        "Empieza de cero con R1 de 4, R2 de 4 y R3 de 3. Conserva las dos primeras y manda la última a revisión por exceder diez. Confirma el límite real con el almacén.",
        "dominio propiedad cola"),
}


def workshop():
    cards = []
    for key, (title, question, contrast, interaction, first, hint, goal, test, bonus, sources) in MISSIONS.items():
        cards.append(f'''<article class="card mission" data-mission="{key}">
        {illustration(title, contrast, interaction)}
        <p class="kicker">Misión · 15 a 45 min</p><h3>{title}</h3>
        <p class="challenge">{question}</p>
        <div class="workbench">{simulator(key)}<div><p>{first}</p>
        <details><summary>Dame una pista</summary><p>{hint}</p></details>
        {request("Solo lectura. Quiero " + goal + ". Repite el problema, señala una duda y explica cómo comprobarlo en local. Detente antes de editar o conectar servicios.")}
        <details><summary>Completar el reto en mi repo</summary><p>{test}</p>
        {'<a href="#lote">Simular recepciones</a>' if key == "tacsa" else ""}<details><summary>Revancha</summary><p>{bonus}</p></details>
        <a href="dia-19.html">Día 19 · Pon a prueba tu verificador</a></details>
        {refs(sources)}</div></div></article>''')
    return f'''<section id="empieza">
    {illustration("Ensaya en una copia", "un cambio afecta el original. Con ella, puedes volver al inicio", "alterna la copia y el original antes de editar")}
    <h2>Empieza aquí</h2><div class="switcher">{picker()} <a data-resume href="dia-01.html">Día 1</a></div>
    <p class="note">Casos ficticios (interpretación). <a href="#stack">Prepara una copia local sin datos privados</a>.</p>
    <details class="sandbox"><summary>Ensaya en una copia</summary>{simulator("copia")}</details>
    {''.join(cards)}{journal("reto")}</section>'''


def quiz(question, choices, right, explanation, keys, demo):
    buttons = "".join(f'<button type="button" data-answer="{int(i == right)}">{choice}</button>'
                      for i, choice in enumerate(choices))
    return f'''<article class="card quiz">
    {illustration(question, demo, "elige una opción y revela la consecuencia paso a paso")}
    <h3>{question}</h3>{diagram(*QUIZZES[keys])}<div class="choices">{buttons}</div><p role="status"></p>
    <details><summary>Ver razonamiento</summary><p>{explanation}</p></details>{refs(keys)}</article>'''


def arcade():
    return [
        quiz("Dos puertas · ¿Qué dejas avanzar sin revisión previa?",
             ["Probar un color en una copia", "Enviar el ticket a 300 correos"], 0,
             "Puedes descartar el color. Revertir el código deja los correos en las bandejas. Separa la vista previa del envío y pide revisión antes de activarlo.",
             "puerta critico", "el correo sale al probar. Con ella, solo se ve el borrador"),
        quiz("Caza el error · ¿Qué prueba detecta un cálculo roto?",
             ["Asignar total = 120 y comprobar total == 120", "Llamar a calcular([80, 40]) y esperar 120"], 1,
             "La primera comprueba tu propio dato. La segunda llama a la función. Haz que devuelva 0 en una copia y verifica que la segunda falle. Agrega una cuenta vacía para detectar un 120 fijo.",
             "verde mutacion", "el 120 fijo pasa. Con ella, una cuenta vacía lo delata"),
        quiz("El video muestra el cambio de ayer. El código cambió hoy. ¿Ya apruebas?",
             ["Sí, se ve bien", "Repito el flujo sobre la versión de hoy"], 1,
             "Anota la versión, abre la vista previa correspondiente y reproduce el caso. Si dos intentos fallan, guarda el bloqueo y detente.",
             "lanzar alarma", "el video es de otro cambio. Con ella, el video y la versión coinciden"),
        '''<article class="card" id="lote">
        <!-- ilustracion: Dos saldos finales iguales pueden esconder errores. Sin historial se duplica R1, con historial se ve en la segunda fila. Interacción sugerida, avanza una recepción a la vez. -->
        <h3>TACSA · Apuesta por el segundo saldo</h3>
        <p>Orden de diez cajas. Llegan R1 de 4, R1 de 4, R2 de 6 y R1 de 5. ¿Basta con limitar la suma a diez?</p>
        ''' + inventory() + '''<div data-simulator hidden><div class="choices"><button data-step>Recibir una fila</button><button data-reset>Reiniciar</button><button data-rematch>Otro lote</button></div>
        <p data-batch></p><ol aria-live="polite"></ol></div>
        <details><summary>Revelar la trampa</summary><p>Con el tope sale 4, 8, 10, 10. Por folio sale 4, 4, 10, 10. R1 de 5 entra en conflicto con la cantidad original. En el otro lote, dos folios distintos sí pueden traer cuatro cajas cada uno. El ejemplo solo guarda datos en memoria.</p></details>'''
        + refs("dominio propiedad") + '</article>',
    ]


def lesson(title, text, keys, contrast, interaction="mueve un control y observa en qué momento cambia la decisión"):
    return f'''<article class="card">{illustration(title, contrast, interaction)}
    <h3>{title}</h3><p>{text}</p>{challenge(LESSONS[keys])}{refs(keys)}</article>'''


def bridges():
    return [
        lesson("Dictar → confirmar", "Theo cuenta que al dictar se perdió una negación. Aplica la reformulación de Lauren. Antes de avanzar, pide al agente que enumere qué queda prohibido. <a href='dia-01.html'>Practica el resumen</a>.", "dictado objetivo", "se pierde el límite. Con ella, detectas el permiso equivocado"),
        lesson("Fallo → prueba de la prueba", "Matt advierte que una comprobación automática puede engañar. Lauren describe la prueba de mutación. Reintroduce el fallo en una copia y conserva también un caso válido. <a href='dia-19.html'>Prueba la defensa</a>.", "alarma mutacion probar", "el fallo pasa en verde. Con ella, el caso sembrado falla"),
        lesson("Mapa → relevo", "El mapa de Lauren explica cómo llegar a una función. Usa el relevo de Dex para comprobar si sigue vigente. Abre otra sesión y encuentra el alta de una entrega sin pegar el chat. <a href='dia-14.html'>Ensaya el relevo</a>.", "mapa relevo", "la sesión empieza perdida. Con ella, llega al alta"),
        lesson("Del juego a una regla de código", "Lauren identifica código que corre en cada cuadro y limita la creación de objetos ahí. Ubica una ruta frecuente del juego, mídela y corrige también el ejemplo viejo que el agente podría copiar. <a href='dia-05.html'>Quita la causa</a>.", "cuadro copiar", "se repite una asignación por cuadro. Con ella, el editor la marca"),
        lesson("Evento → memoria → apagado", "Lauren propone usar una cola como memoria. Theo documentó filtros y eliminación de duplicados en tareas por webhook. Simula dos avisos iguales, uno tardío y uno con el flujo apagado. <a href='dia-25.html'>Comprueba el apagado</a>.", "cola duplicados", "dos avisos crean dos tareas. Con ella, queda una"),
        lesson("Dos intentos fallidos → medir", "Theo tuvo que instrumentar y leer código para alcanzar su meta. Dex insiste en conservar la comprensión del sistema. Tras dos intentos, registra el valor de entrada y la primera salida inesperada. <a href='dia-26.html'>Mide el cambio</a>.", "medir entender", "se repite la hipótesis. Con ella, localizas el primer desvío"),
        lesson("Retrospectiva → caso reservado", "Dex propone guardar ejecuciones exitosas como evaluaciones. Matt pide volver a medir las mejoras del propio proceso. Prueba una regla nueva con un caso que no usaste al escribirla. <a href='dia-30.html'>Decide si la conservas</a>.", "evaluar repetir", "se acumulan reglas. Con ella, se retira la que estorba"),
    ]


def debates():
    return [
        quiz("¿Otra revisión o correr el caso? Ya tienes dos opiniones sobre el cobro.",
             ["Pedir una tercera opinión", "Repetir el cobro con un proveedor falso"], 1,
             "Boris valora la revisión de Claude. Lauren cuestiona revisar sin ejecutar ni usar una comprobación determinista. Reproduce el doble toque y cuenta cargos. Luego revisa el cambio que los evita.",
             "review matiz sospecha", "tres opiniones pueden coincidir en un error. Con ella, se cuentan los efectos"),
        quiz("Una línea cambia el color del botón. Ahora esa línea envía un correo. ¿Qué cambia?",
             ["Reviso el efecto antes de activarlo", "Nada, sigue siendo una línea"], 0,
             "Matt separa cuánto planear de cuándo revisar. Lauren también reserva áreas críticas para revisión humana. Un cambio corto puede tener consecuencias difíciles de revertir.",
             "separar puerta critico", "el tamaño decide el permiso. Con ella, decide el efecto"),
        lesson("¿Para quién es fácil mantener el código?", "Dex considera mala señal que cueste cambiarlo. Lauren distingue el costo para una persona del costo para un agente y sí valora el segundo. Agrega propina en una copia del POS. Cuenta los lugares que tuvieron que cambiar y busca totales que ya no coincidan.", "cambio mantener", "quedan dos totales distintos. Con ella, una sola regla calcula ambos"),
        lesson("¿Quién decide la arquitectura?", "El 7 de octubre Matt atribuyó a los agentes capacidad estratégica con pocos incentivos. El 12 cuestionó su estrategia. Compara dos diseños del almacén y luego exige devoluciones parciales. Elige con evidencia qué dato conservar.", "estrategia pensar", "gana el primer diseño. Con ella, la devolución pone a prueba ambos"),
        lesson("¿Diez proyectos o una meta?", "Lauren relata trabajar con diez o más proyectos en paralelo. Dex recomienda concentrarse en menos. Si tienes una hora, fija una entrega y cuenta cuántas interrupciones te impiden terminar. Divide las pruebas independientes solo si puedes revisar ambas.", "paralelo foco", "las revisiones se acumulan. Con ella, cierras una entrega"),
        lesson("¿Evaluaciones o personas?", "Matt prefiere escuchar a quienes usan sus skills. Dex convierte ejecuciones buenas en evaluaciones. Para descubrir dónde se pierde un cliente, observa un intento. Para detectar que reapareció el fallo, conserva ese recorrido como prueba.", "escuchar evaluar", "solo pruebas lo previsto. Con ella, incorporas el tropiezo real"),
    ]


def stack():
    return [
        lesson("1 · Elige el hilo y el límite", "Theo incluyó Claude Code, Codex y Grok Build entre las opciones de T3 Code en diciembre. Usa la que tengas lista. Anota el objetivo, el tiempo y qué queda prohibido. Trabaja con datos ficticios. Si necesitas permisos, frena y revisa el efecto.", "build puerta", "se edita en el proyecto equivocado. Con ella, confirmas el hilo"),
        lesson("2 · Encuentra el punto de regreso", "En tu copia local revisa <code>git status --short --branch</code> y <code>git rev-parse --short HEAD</code>. Guarda la referencia y respeta cambios previos. Lee cómo arrancar en el repo. Ensaya volver a la versión inicial en otra copia antes de autorizar cambios.", "puerta relevo", "se pierde la referencia inicial. Con ella, recuperas el estado"),
        lesson("3 · Una prueba compartida", "Arranca sin instalar nada extra. Si tienes pstack, reutiliza su ruta de verificación. Si falta, anota los pasos manuales. En otro hilo entrega solo versión, objetivo, comando, datos y resultado esperado. Compara lo que vio.", "inicio mapa relevo", "el resultado depende del chat. Con ella, otro hilo lo reproduce"),
        lesson("4 · Cierra o declara el bloqueo", "Revisa <code>git diff</code>, <code>git diff --cached</code> y los archivos nuevos con <code>git status --short</code>. Si hay diferencias sin explicar, detente. Grok Bot es una integración opcional distinta de elegir Grok Build para programar.", "bot build critico", "el archivo nuevo pasa inadvertido. Con ella, se ve el conjunto completo"),
    ]


SECTION_DEMOS = {
    "recetas": ("una orden ambigua dispara cambios. Con ella, el agente aclara primero", "alterna el pedido y compara los cambios"),
    "planear": ("se construye la solución equivocada. Con ella, una pregunta evita retrabajo", "elige el alcance y descubre qué preguntar"),
    "verificar": ("solo ves el final. Con ella, ves dónde falla el trayecto", "avanza cuadro por cuadro"),
    "reglas": ("se repite el bug. Con ella, lo frena la prueba", "reintroduce el error"),
    "contexto": ("el agente sigue una pista vieja. Con ella, encuentra la función", "quita una instrucción y mide los desvíos"),
    "auditar": ("optimizar rompe otro flujo. Con ella, proteges una segunda métrica", "ajusta el presupuesto y mira ambas métricas"),
    "t3": ("el hilo abre otra copia. Con ella, coincide la versión", "cambia de máquina y compara commits"),
    "grok": ("cada aviso despierta al bot. Con ella, se filtran duplicados", "repite un evento y apaga la cola"),
    "diseno": ("el error borra el avance. Con ella, puedes reintentar", "alterna prototipos y falla un envío"),
    "stack": ("la segunda sesión depende del chat. Con ella, reproduce la prueba", "oculta el chat y pide el relevo"),
    "linea": ("se aplica un consejo fuera de fecha. Con ella, ves cómo cambió", "mueve el mes y compara las recomendaciones"),
    "choques": ("decides por autoridad. Con ella, decides por consecuencia", "cambia de datos ficticios a reales y vuelve a votar"),
    "plan": ("se acumulan lecturas. Con ella, se acumulan pruebas", "avanza por entrega y revela el caso sorpresa"),
    "arcade": ("una prueba vacía pasa. Con ella, aparece el fallo", "elige qué código ejecutar"),
    "conexiones": ("las técnicas quedan aisladas. Con ella, una prueba alimenta la siguiente sesión", "ordena los pasos y simula el relevo"),
}


def library(sections):
    blocks = []
    nav = ['<a href="#principios">Underlying Principles</a>']
    for sid, title, lead, cards in sections:
        if sid != "plan":
            nav.append(f'<a href="#{sid}">{escape(title.split(". ", 1)[-1])}</a>')
        blocks.append(f'''<section id="{sid}" class="topic">
        {illustration(title, *SECTION_DEMOS[sid])}
        <details><summary><h2>{escape(title)}</h2></summary>
        <div class="chapter"><div class="intro"><p class="section-lead"><span class="interp">(interpretación)</span> {lead}</p>
        {simulator("empieza" if sid == "recetas" else sid)}</div>
        <div class="entries">{''.join(cards)}</div></div></details></section>''')
    return f'''<nav class="toc" aria-label="Secciones"><div class="wrap">
        <a href="#empieza">Mi reto</a><a href="#arcade">Jugar</a><a href="plan.html">Plan de 30 días</a>
        <details><summary>Índice</summary><div class="directory">{''.join(nav)}</div></details>
        </div></nav>''', ''.join(blocks)
