const months = ["julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"];
window.guideDemos = {
  arcade({ step, value, mode, write, show, display }) {
    const total = value ? 0 : 80 + 40;
    const actual = mode ? total : 120;
    const caught = actual !== 120;
    show("literal", !mode);
    show("function", mode);
    write("total", step ? total : "?");
    write("test", step === 2 ? (caught ? "FALLA" : "PASA") : "¿120?");
    display(step ? (mode ? "LA PRUEBA LEE LA CAJA" : "LA PRUEBA LEE EL PAPEL") : "¿DE DÓNDE SALE EL TOTAL?", step / 2);
    return [
      ["Dos fuentes", "El papel dice 120. ¿Puede pasar la prueba aunque se rompa la caja?", "Sumar en la caja"],
      ["Comparar", `La caja devuelve ${total}. La prueba compara ${actual} con 120.`, "Veredicto"],
      [caught ? "Lo atrapaste" : value ? "Falso positivo" : "Suma correcta", caught ? "La prueba falló al romper la función. Quita el fallo para comprobar la otra mitad." : value ? "La prueba leyó la respuesta del papel. Aprobó sin mirar el cero de la caja." : "La caja dio 120. Rompe la función para comprobar que tu prueba responde.", "Cambiar prueba"],
    ];
  },

  conexiones({ step, value, mode, write, part, display }) {
    const recorded = value && mode;
    const transferred = recorded && step === 2;
    for (const [i,key] of ["first","middle","last"].entries()) {
      const active = i === 0 ? (mode || step) : i === 1 ? value && step : transferred;
      const node = part(key);
      node.style.transformOrigin = `${88 + i*158}px 198px`;
      node.style.transform = active ? "rotate(32deg)" : "";
    }
    write("result", step && value ? "b72 · TOTAL $120" : "SIN REGISTRO");
    display(step === 2 ? (transferred ? "RELEVO · $120" : "RELEVO · ?") : mode ? "PROBAR → ANOTAR → PASAR" : "PASAR → PROBAR → ANOTAR", step / 2);
    return [
      [mode ? "Probar" : "Pasar", mode ? "Ejecutas la prueba en b72 antes de pasar la tarea." : "Entregas el resumen a otro hilo antes de hacer la prueba.", mode ? "Leer el total" : "Probar después"],
      ["Registrar", value ? "El caso devuelve $120. Solo un relevo enviado después incluye esta cifra." : "El resultado quedó en pantalla, sin guardar.", "Abrir el relevo"],
      [transferred ? "Lo lograste" : "Cadena rota", transferred ? "El otro hilo puede comparar el total de b72 con $120." : value ? "La entrega salió antes que la prueba. Invierte el orden." : "El hilo siguiente no tiene un total esperado. Activa el registro.", "Invertir el orden"],
    ];
  },

  plan({ value, step, mode, write, part, display }) {
    const [day, name, challenge, result] = [
      [7, "JUEGO", "El personaje corre al doble de velocidad.", "El video muestra el cruce del muro en un solo cuadro."],
      [14, "SITIO", "El cliente tiene un nombre de 60 caracteres.", "Otro hilo reproduce el recorte en móvil con ese nombre."],
      [21, "CAJA", "La caja se reinicia justo al cobrar.", "La consulta por folio muestra un solo cargo tras el reinicio."],
      [30, "ALMACÉN", "Llegan cuatro cajas con un folio nuevo.", "El registro conserva ambos folios aunque coincida la cantidad."],
    ][value - 1];
    write("day", "DÍA " + day);
    write("project", name);
    write("stamp", step === 2 ? (mode ? "CON PRUEBA" : "SIN PRUEBA") : "¿LISTO?");
    part("leaf").style.transform = `translate(${-16 * value - 38 * step}px, ${10 * value + 25 * step}px)`;
    display(`ENTREGA ${value} / 4 · ${name}`, step / 2);
    return [
      ["Cerrar etapa", "El calendario marca el final de esta etapa. Intenta demostrar que tu prueba resiste otro caso.", "Revelar sorpresa"],
      ["Caso nuevo", challenge, mode ? "Ejecutar la prueba" : "Cerrar sin probar"],
      [mode ? "Evidencia" : "Falta demostrar", mode ? result : "Pasaron los días y aún no sabes qué ocurre en este caso. Prueba el cambio.", "Comparar entregas"],
    ];
  },

  choques({ value, step, mode, part, display }) {
    const stopped = value && mode;
    const sent = !stopped && step === 2 && value;
    const x = step === 2 && !stopped ? 333 : step * 56;
    part("mail").style.transform = `translate(${x}px,${-.48*x}px)`;
    part("review").style.transform = stopped ? "translate(119px,57px)" : "";
    display(sent ? "300 CORREOS ENVIADOS" : stopped && step ? "ENVÍO EN REVISIÓN" : value ? "300 DIRECCIONES REALES" : "VISTA PREVIA LOCAL", step / 2);
    return [
      ["Decisión", "Prueba con datos ficticios y luego con reales. Todo ocurre aquí, sin mandar correos.", "Revisar la vía"],
      ["Permiso", stopped ? "El envío saldría de la app. La revisión detiene el tren." : value ? "El recorrido está libre hasta las bandejas de entrada." : "La vista previa termina en tu máquina.", "Procesar el cambio"],
      [sent ? "Irreversible" : stopped ? "A tiempo" : "Ensayo local", sent ? "Deshacer el código no recupera los correos. Cambia el permiso y repite." : stopped ? "La persona responsable aún puede detenerlo. Ningún correo salió." : "Puedes descartar la vista previa sin afectar a nadie.", "Cambiar permiso"],
    ];
  },

  linea({ value, step, mode, part, display }) {
    const facts = [
      "Matt renombra una skill para escribir instrucciones en AGENTS.md.",
      "Boris cuenta que su equipo usa Auto mode.",
      "Dex muestra cómo revisar cambios con /show-me.",
      "Boris pide objetivo, esfuerzo y forma de verificar.",
      "Dex anuncia la unión de HumanLayer con Factory.",
      "Lauren propone activar el bot por eventos.",
    ];
    const month = value - 7;
    const selected = mode ? month : 5;
    const [x,y] = [[178,81],[306,20],[306,112],[178,173],[178,265],[306,204]][selected];
    part("cursor").style.transform = `translate(${x}px,${y}px)`;
    display(`BUSCAS ${months[month]} · LEES ${months[selected]}`.toUpperCase(), step / 2);
    return [
      ["Fecha", "Reconstruye lo que se publicó en " + months[month] + ". ¿Sirve leer solo el último mes?", "Leer la ficha"],
      [months[selected], facts[selected], "Comprobar fecha"],
      [selected === month ? "Coincide" : "Fuera de fecha", selected === month ? facts[month] + " Es un ejemplo de ese mes." : "El consejo es posterior. En " + months[month] + ", " + facts[month], "Cambiar fuente"],
    ];
  },

  principios({ sim, step, value, mode, display }) {
    const select = sim.querySelector("select");
    const author = select.value;
    const evidence = Array.from(document.querySelectorAll(".principle .matrix tbody"))
      .filter(table => table.rows[select.selectedIndex].cells[value - 6].querySelector("a"));
    const first = evidence[0]?.closest("article").querySelector("h3").textContent.replace(/^\d+/, "");
    const count = evidence.length;
    display(`${author} · ${months[value-7]} · ${mode ? count : "?"}/8`.toUpperCase(), mode ? .5 + step / 4 : 0);
    return [
      ["Hipótesis", "¿Hay citas de este autor en los ocho principios durante el mes elegido?", "Examinar ejemplos"],
      ["Fuentes", mode ? first ? "Un ejemplo aparece en «" + first + "»." : "Ninguna matriz de la guía reúne este autor y mes." : "Presupones que todos están de acuerdo sin consultar lo que dijeron.", "Evaluar la idea"],
      [mode ? "Citas seleccionadas" : "Sin comprobar", mode ? `Hay ejemplos en ${count} de 8 principios. Una casilla vacía tampoco prueba desacuerdo.` : "Todavía no sabes si hay una cita. Contrasta la hipótesis con las matrices.", "Cambiar criterio"],
    ];
  },
};
