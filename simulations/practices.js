// All amounts and limits in these small exercises are illustrative.
window.practiceDemos = {
  planear({ mode, step, value, display, part }) {
    const extras = mode ? 0 : value - 1;
    const scope = mode ? 1 : value;
    [...part("fields").children].forEach((node, i) => node.classList.toggle("ink", i < scope));
    display(`${scope} de 6 campos · ${extras} de más`, mode ? .5 + step / 4 : step / 6);
    return [
      ["Alcance", "Mueve la regla. El agente piensa modificar " + value + (value === 1 ? " campo." : " campos."), mode ? "Confirmar el límite" : "Empezar a editar"],
      ["Decisión", mode ? "Preguntas qué no debe cambiar. El cliente pide conservar todo salvo el teléfono." : "El agente da por bueno el alcance inicial. Todavía no conoce el límite.", "Comparar con el pedido"],
      [extras ? "Retrabajo" : "En alcance", extras ? `Hay que revertir ${extras} cambios innecesarios. Pregunta antes de editar.` : "Solo cambia el teléfono. Compara qué pasa si el agente propone seis campos.", "Cambiar estrategia"],
    ];
  },

  reglas({ value, mode, step, display, show }) {
    const bad = value && step > 0;
    const blocked = mode && bad && step === 2;
    const price = bad ? -20 : 0;
    show("failed", bad);
    show("passed", !bad);
    display(blocked ? "BLOQUEADO · −$20" : `TOTAL · ${bad ? "−$20" : "$0"}`, mode ? step / 2 : 0);
    return [
      ["Corrección", "Un cupón de $100 sobre $80 deja el precio en cero. Otro cambio podría quitar ese límite.", "Aplicar otro cambio"],
      ["Repetición", `El cálculo devuelve ${price}. ` + (mode ? "La prueba exige un total mayor o igual a cero." : "El aviso quedó en un chat anterior."), "Intentar publicar"],
      [blocked ? "Frenado en CI" : bad ? "Regresión" : "Correcto", blocked ? "La prueba rechaza el precio negativo. Desactiva el error para comprobar que la versión buena pasa." : bad ? "Volvió el precio negativo. Un mensaje viejo no detiene la publicación." : "El precio sigue en cero. Activa el error para poner a prueba la defensa.", "Cambiar defensa"],
    ];
  },

  contexto({ mode, step, value, display, part }) {
    const detours = mode ? 0 : value;
    const opened = step === 0 ? 0 : step === 1 ? Math.min(1, detours) : detours;
    const route = step === 1 && detours ? "altas.js" : "pedidos.js";
    display(step === 0 ? `${value} pistas viejas · 1 vigente` : `${route} · ${opened} desvíos`, mode ? .68 + .16 * step : (8 - value) / 12);
    part("history").style.opacity = value / 8;
    return [
      ["Preparar", "En este archivo simulado cada pista vieja apunta a una ruta que ya no existe.", "Buscar el alta"],
      ["Primer intento", detours ? "La primera pista manda a altas.js. Esa ruta se eliminó." : "La ruta vigente lleva directo a pedidos.js.", "Contar desvíos"],
      ["Resultado", `Abres ${detours + 1} archivo${detours ? "s" : ""} para encontrar el alta. Quita pistas o cambia de estrategia y compara.`, "Comparar rutas"],
    ];
  },

  auditar({ mode, step, value, display, part }) {
    // Four images of two units each. Compression halves each image in this example.
    const size = mode ? 1 : 2;
    const photos = Math.min(4, Math.floor(value / size));
    const cost = photos * size;
    display(`${cost} MB · ${photos}/4 fotos visibles`, step / 2);
    for (let i=0; i<4; i++) part("photo" + i).classList.toggle("faint", i >= photos);
    return [
      ["Presupuesto", "Cuatro fotos de 2 MB. Mueve el límite de descarga y observa cuántas siguen visibles.", "Optimizar"],
      ["Cambio", mode ? "Comprimimos cada foto a 1 MB en esta simulación. Deben seguir visibles las cuatro." : "Se omiten las fotos que no caben. El peso queda por debajo del límite o justo en él.", "Auditar la galería"],
      [photos === 4 ? "Lo lograste" : "Galería incompleta", photos === 4 ? "Pasan las dos condiciones. Busca el menor presupuesto que conserva las cuatro fotos." : `Faltan ${4 - photos} fotos. Proteger solo el peso ocultaría el fallo.`, "Cambiar estrategia"],
    ];
  },

  t3({ mode, step, value, display, show, part }) {
    const remote = value && !(mode && step > 0);
    const version = remote ? "a41" : "b72";
    show("correct", step === 2 && value && !remote);
    show("wrong", step === 2 && remote);
    show("transfer", value);
    part("transfer").style.transform = `translate(${step*57.5}px,${step*-29}px)`;
    display(`LOCAL b72 → ${value ? "REMOTA" : "LOCAL"} ${version}`, step / 2);
    return [
      ["Elegir equipo", "¿La máquina que ejecutará la prueba tiene tu cambio b72?", mode ? "Comparar versiones" : "Enviar tarea"],
      ["Ejecución", mode && value ? "Detectas a41 en la máquina remota. Seleccionas una copia limpia de b72 y la pruebas." : "La prueba corre en " + version + ". El resultado corresponde solo a esa versión.", "Leer evidencia"],
      [remote ? "Versión distinta" : "Coinciden", remote ? "La ejecución pasó en a41. Todavía no demuestra nada sobre b72." : "La evidencia contiene b72, la versión que querías comprobar.", "Comparar versiones"],
    ];
  },

  grok({ mode, step, value, display, part }) {
    const count = mode ? 1 : value;
    const jobs = count === 1 ? "1 tarea" : count + " tareas";
    display(step < 2 ? `${value} aviso${value > 1 ? "s" : ""} · ${jobs}` : `APAGADO · ${jobs} · 0 nuevas`, step / 2);
    part("parcels").textContent = "×" + count;
    return [
      ["Aviso repetido", "Cada aviso trae el mismo ID. Mueve el contador para simular varios reintentos.", "Procesar avisos"],
      ["Cola", mode ? "Se guarda el ID al recibirlo por primera vez. Los avisos repetidos se ignoran." : `El bot crea una tarea por aviso. Sobran ${count - 1}.`, "Apagar y reenviar"],
      ["Bot apagado", "El nuevo aviso no crea trabajo. Apagar la cola no deshace las tareas que ya salieron.", "Cambiar filtro"],
    ];
  },

  diseno({ mode, step, value, display, part, write }) {
    const saved = step === 0 || mode ? value : 0;
    display(`${saved} de ${value} campos conservados`, step / 2);
    for (const [i, mark] of [...part("form").children].entries()) {
      mark.style.opacity = i < saved ? 1 : 0;
    }
    write("button", ["ENVIAR", "SIN RED", saved ? "REENVIAR" : "RELLENAR"][step]);
    return [
      ["Prototipo", "La pantalla inicial se ve igual en las dos versiones. Llena uno o varios campos.", "Fallar el envío"],
      ["Sin red", mode ? "El formulario conserva lo escrito hasta que el servidor confirma." : "El primer intento vació el formulario antes de recibir confirmación.", "Reintentar"],
      ["Segundo intento", mode ? "Reenvías sin repetir ningún campo. La diferencia estaba en la interacción." : `Hay que volver a escribir ${value} campos. La foto inicial ocultaba ese coste.`, "Cambiar prototipo"],
    ];
  },

  stack({ mode, step, value, display }) {
    const ready = !value || mode;
    display(ready ? "b72 · probar · total 120" : "0/3 datos disponibles", ready ? .5 + step / 4 : 0);
    return [
      ["Preparar", "El caso necesita tres datos. Cierra el chat y observa cuáles sobreviven.", "Abrir otro hilo"],
      ["Relevo", mode ? "El nuevo hilo recibe versión, comando y valor esperado por escrito." : value ? "La versión y el comando quedaron en la conversación cerrada." : "El chat sigue abierto y presta las pistas. Intenta cerrarlo.", "Repetir la prueba"],
      [ready ? "Prueba repetida" : "Faltan datos", ready ? "La copia b72 devuelve 120. Comprueba si funciona sin el chat." : "El nuevo hilo ni siquiera sabe qué versión ejecutar. Deja una ficha de relevo.", "Cambiar relevo"],
    ];
  },
};
