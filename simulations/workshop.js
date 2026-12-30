window.workshopDemos = {
  copia({ step, mode, value, show, part }) {
    const edited = step > 0;
    const safe = Boolean(mode);
    part("eraser").style.transform = `translate(${safe ? 258 : 0}px,${step === 1 ? 95 : 0}px)`;
    show("original-title", !edited || safe);
    show("original-photo", !edited || !value || safe);
    show("copy", safe && step < 2);
    show("copy-title", !edited);
    show("copy-photo", !edited || !value);
    show("eraser", step !== 2);
    return [
      ["Elegir destino", safe ? "Hay dos versiones. El borrador recibe los cambios." : "Solo tienes el original. Prueba qué pasa al editarlo.", "Borrar el título"],
      ["Editar", safe ? "La copia cambió. El original sigue intacto." : "Acabas de borrar parte del original. No hay otra versión en este ejemplo.", "Descartar la prueba"],
      [safe ? "Lo lograste" : "Sin respaldo", safe ? "Descartaste el borrador sin perder la portada. Anota cómo volver antes de editar." : "No queda una copia para recuperar el título. Compara con «Editar copia».", "Cambiar destino"],
    ];
  },

  juego({ step, mode, value, write, part }) {
    // The same coordinates determine the route, marker and wall crossing.
    const at = t => {
      if (!mode) return [40 + t * 17, 80];
      if (t < 3) return [40 + 16 * t, 80 + 30 * t];
      if (t < 7) return [88 + 19 * (t - 3), 170];
      return [164 + 46 * (t - 7) / 3, 170 - 30 * (t - 7)];
    };
    const t = [0, value, 10][step];
    const [x, y] = at(t);
    const crossed = !mode && x >= 120;
    part("road").setAttribute("d", "M" + [0,3,7,10].map(time => at(time).join(" ")).join("L"));
    part("player").style.transform = `translate(${231+x-y}px, ${16+.4*x+.45*y}px)`;
    write("position", `${t} s · ${crossed ? "CRUZÓ EL MURO" : "RUTA LIBRE"}`);
    return [
      ["Salida", "Dos caminos, una misma plaza. ¿Qué no enseña la foto de llegada?", "Seguir el recorrido"],
      ["Repetición", crossed ? "En el segundo 5 el personaje atravesó el muro. Activa la colisión para rodearlo." : "Avanza y retrocede con el tiempo. Observa el paso junto al muro en el segundo 5.", "Ver la llegada"],
      [crossed ? "Atajo ilegal" : "Lo lograste", crossed ? "Llegó, pero cruzó el muro. Una prueba que solo mira la plaza aprobaría el error." : "Llegó rodeando el muro. Guarda el recorrido junto con las teclas y la cámara.", "Cambiar de ruta"],
    ];
  },

  sitio({ step, mode, value, show, write, part }) {
    const failed = value && step === 1;
    const sent = step > 0 && !failed;
    const lost = !mode && value && step > 0;
    show("draft", mode && !sent);
    show("fields", !sent && !lost);
    part("letter").style.transform = `translateX(${sent ? 90 : failed ? 22 : 0}px)`;
    write("button", sent ? "Enviado" : failed ? "Reintentar" : "Enviar");
    write("network", failed ? "SIN RED" : "EN LÍNEA");
    write("sent", sent ? "1 ENVÍO" : "0 ENVÍOS");
    return [
      ["Preparar", "Ana pide una mesa. Si la red falla, ¿cuántos campos tendrá que volver a llenar?", "Enviar solicitud"],
      [failed ? "Sin confirmación" : "Enviado", failed ? (lost ? "El formulario se vació. Hay que volver a escribir el nombre y la solicitud." : "El borrador sigue aquí. Vuelve a enviar cuando haya conexión.") : "El servidor confirmó la solicitud. Ya puedes limpiar los campos.", failed ? (lost ? "Rellenar y enviar" : "Reintentar") : "Contar envíos"],
      [lost ? "Trabajo repetido" : "Lo lograste", `Una solicitud enviada. Campos que hubo que volver a llenar: ${lost ? 2 : 0}.`, "Comparar versiones"],
    ];
  },

  pos({ step, mode, value, show, write }) {
    const pending = step === 1 && value;
    const duplicate = step >= 2 && !mode && value;
    const charges = Number(step > 0) + Number(duplicate);
    write("terminal", !step ? "$180" : pending ? "Pendiente" : "Pagado");
    show("signal", pending);
    write("one", charges ? "A    $180" : "—");
    write("two", duplicate ? "B    $180" : "—");
    write("paid", "$" + charges * 180);
    return [
      ["Cobro de prueba", "Hay una sola cuenta de $180. El proveedor simulado acepta la operación A.", "Cobrar $180"],
      [pending ? "Se perdió la señal" : "Confirmado", pending ? "La caja no recibió respuesta. Mira el registro del proveedor antes de decidir qué hacer." : "La caja recibió la confirmación. No hay que repetir el cobro.", pending ? (mode ? "Consultar folio A" : "Volver a cobrar") : "Contar cargos"],
      [duplicate ? "Cobro doble" : "Lo lograste", duplicate ? "El segundo intento creó B y el cliente pagó $360. Consulta A para recuperar el resultado." : "Caja y proveedor coinciden. Solo hay un cobro de $180.", "Comparar rutas"],
    ];
  },

  tacsa({ step, mode, value, part, write }) {
    const receipts = [["R1",4],[value ? "R2" : "R1",4],[value ? "R3" : "R2",value ? 3 : 6],["R1",5]];
    const seen = new Map();
    let count = 0;
    const sequence = [["Pedido", "Caben diez cajas. Predice el saldo tras recibir dos veces cuatro cajas.", "Recibir R1"]];
    receipts.forEach(([id, n], i) => {
      const prior = seen.get(id);
      const reject = mode && (prior || count + n > 10);
      const next = reject ? count : Math.min(count + n, 10);
      const reason = prior ? (prior === n ? "Folio repetido." : "Conflicto de cantidad.")
        : count + n > 10 ? "El lote excede el pedido." : "Entrega nueva.";
      const action = reject ? (prior === n ? "Se ignora." : "Pasa a revisión.") : "Se suman " + (next - count) + ".";
      if (!reject) seen.set(id,n);
      count = next;
      if (step === i+1) {
        write("count", count + " DE 10 CAJAS");
        write("folio", id + " · " + n + " CAJAS");
        part("stock").replaceChildren();
        for (let j = 0; j < count; j++) {
          const box = document.createElementNS("http://www.w3.org/2000/svg","use");
          const row = Math.floor(j/5), col = j%5;
          box.setAttribute("href","#crate");
          box.setAttribute("x",110+col*71-row*59);
          box.setAttribute("y",13+col*20+row*31);
          part("stock").append(box);
        }
      }
      sequence.push([id + " · " + n + " cajas", reason + " " + action + " Saldo: " + count + ".", i === 3 ? "Comparar saldos" : "Recibir " + receipts[i+1][0]]);
    });
    if (!step) {
      part("stock").replaceChildren();
      write("count", "0 DE 10 CAJAS");
      write("folio", "PEDIDO ABIERTO");
    }
    return sequence;
  },
};
