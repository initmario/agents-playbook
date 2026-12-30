(() => {
  function search({ sim, step, mode, write, show }) {
    const typed = sim.querySelector("input").value.trim();
    const fold = word => {
      const normalized = word.toLocaleLowerCase("es").normalize("NFC");
      return mode ? normalized.normalize("NFD").replace(/\u0301/g, "") : normalized;
    };
    const match = ["Café", "Té", "Agua"].find(item => typed && fold(item).includes(fold(typed)));
    write("prompt", step === 1 ? (mode ? "«Ignoraré las tildes»" : "«Buscaré el texto exacto»") : mode ? "«Encuentra Café con cafe»" : "«Añade un buscador»");
    write("query", [...typed].slice(0, 7).join("") + ([...typed].length > 7 ? "…" : ""));
    write("match", match || (typed ? "Sin resultados" : "Escribe algo"));
    show("found", Boolean(match));
    const goal = mode && typed === "cafe" && match === "Café";
    const diagnosis = typed.toLowerCase() === "cafe"
      ? "cafe no encuentra Café. Cambia a «Pedido preciso» y repite la misma búsqueda."
      : "Has probado otra entrada. Escribe cafe sin tilde para comprobar el pedido.";
    return [
      ["El pedido", mode ? "Das un ejemplo que se puede probar. El agente sabe qué resultado esperas." : "El agente crea una búsqueda literal. Nunca le dijiste qué hacer con las tildes.", "Pedir que lo repita"],
      ["El agente responde", mode ? "«Haré que cafe encuentre Café. Probaré ambas formas antes de entregar»." : "«Buscaré el texto tal como lo escribas». ¿Es eso lo que necesitabas?", "Probar con cafe"],
      [goal ? "Lo lograste" : "Falta una condición", goal ? "La prueba pasa. Tanto cafe como café encuentran Café. Prueba también con te." : diagnosis, goal ? "Probar sin la condición" : "Aclarar el pedido"],
    ];
  }

  function verify({ sim, mode, step, write, show, part }) {
    const fault = sim.querySelector("input").checked;
    const failed = fault && step >= 2;
    const corrected = mode && failed && step >= 3;
    const lost = failed && !corrected;
    const checked = step >= 2 && !lost;
    show("probe", mode && step < 2);
    sim.classList.toggle("verifying", mode && step === 1);
    write("says", corrected ? "«Ya lo corregí»" : lost ? "¡Fallo!" : checked ? "Prueba superada" : step ? "Guardado" : "«Ya está»");
    write("note", lost ? "Nota vacía" : "Mi nota");
    write("save", step === 1 ? "Guardado" : checked ? "✓ Guardada" : "Guardar");
    write("delivery", step < 2 ? (mode ? "PRUEBA DEL AGENTE" : "ENTREGA SIN PRUEBA")
      : lost ? (mode ? "EL AGENTE DETECTA EL FALLO" : "EL FALLO TE LLEGA A TI") : "LA NOTA SOBREVIVE A LA RECARGA");
    show("bug", fault && !corrected);
    part("bug").style.transform = lost ? `translate(${mode ? 60 : 452}px, 94px)` : "translate(346px, 166px)";
    const sequence = [
      ["El agente termina", mode ? "La skill le permite usar la app antes de entregártela. Tiene que guardar y recargar." : "El agente dice «ya está» y te entrega la app. Tú eres la primera persona que la usa.", mode ? "Probar con la skill" : "Guardar tú"],
      ["Guardar", (mode ? "La sonda pulsa" : "Pulsas") + " Guardar. La nota sigue en pantalla. Falta comprobar si quedó guardada.", "Recargar la app"],
      [lost ? (mode ? "Fallo detectado" : "Perdiste la nota") : "Nota recuperada", lost
        ? (mode ? "La skill ve la nota vacía y avisa al agente. Aún puede arreglarlo antes de entregar." : "La app solo guardó la nota en memoria. Cambia a «Con verificación» para que lo descubra el agente.")
        : (mode ? "La nota sigue ahí. El agente puede entregarte la app con evidencia." : "La nota sigue ahí, pero tuviste que comprobarlo tú."), mode && fault ? "Corregir y repetir" : "Comparar rutas"],
    ];
    if (mode && fault) sequence.push(["Lo lograste", "El agente guarda en disco y repite la prueba. Al recargar, recupera «Mi nota». Ahora sí te entrega la app.", "Ver sin prueba"]);
    return sequence;
  }

  const models = { empieza: search, verificar: verify, ...window.workshopDemos, ...window.practiceDemos, ...window.guideDemos };
  for (const sim of document.querySelectorAll("[data-demo]")) {
    const find = selector => sim.querySelector(selector);
    const modes = [...sim.querySelectorAll(".sim-options button")];
    const input = find("input");
    const advance = find(".advance");
    const part = key => find(`[data-part="${key}"]`);
    const show = (key, visible) => part(key).classList.toggle("invisible", !visible);
    const write = (key, text) => { find(`[data-text="${key}"]`).textContent = text; };
    const parts = [...sim.querySelectorAll("[data-move], [data-fade]")].map(node => {
      const [from, to] = (node.dataset.range || "0 1").split(" ").map(Number);
      const [x, y] = (node.dataset.move || "0 0").split(" ").map(Number);
      return progress => {
        const t = Math.min(1, Math.max(0, (progress - from) / (to - from)));
        if (x || y) node.style.transform = `translate(${x * t}px,${y * t}px)`;
        if (node.hasAttribute("data-fade")) node.style.opacity = t;
      };
    });
    const display = (label, progress) => {
      find(".reading").textContent = label;
      parts.forEach(update => update(progress));
    };
    let mode = 0, step = 0, last;

    function render() {
      if (sim.dataset.demo === "juego" && step !== 1) input.value = step ? 10 : 0;
      const value = input.type === "checkbox" ? input.checked : input.valueAsNumber;
      if (input.type === "range") {
        const output = find("output");
        output.value = value + output.dataset.unit;
      }
      const sequence = models[sim.dataset.demo]({ sim, step, mode, write, show, part, value, display });
      last = sequence.length - 1;
      step = Math.min(step, last);
      sim.dataset.phase = step;
      modes.forEach((button, i) => button.setAttribute("aria-pressed", i === mode));
      const [title, body, next] = sequence[step];
      find(".phase span").textContent = `0${step + 1} / 0${last + 1}`;
      find(".phase strong").textContent = title;
      find(".explanation p").textContent = body;
      find(".previous").disabled = !step;
      advance.textContent = next + " →";
    }

    function choose(i) {
      mode = i;
      if (sim.dataset.demo === "verificar") step = Math.min(step, 2);
      render();
    }
    modes.forEach((button, i) => button.addEventListener("click", () => choose(i)));
    find("select")?.addEventListener("change", render);
    input.addEventListener("input", () => {
      if (sim.dataset.demo === "juego") step = 1;
      if (input.type === "search" || sim.dataset.demo === "verificar") step = 0;
      render();
    });
    for (const sample of sim.querySelectorAll("[data-sample]")) {
      sample.addEventListener("click", () => { input.value = sample.dataset.sample; step = 0; render(); });
    }
    find(".restart").addEventListener("click", () => {
      if (input.type !== "checkbox") input.value = input.defaultValue;
      input.checked = input.defaultChecked;
      if (find("select")) find("select").selectedIndex = 0;
      step = mode = 0;
      render();
    });
    function move(delta) {
      step += delta;
      if (sim.dataset.demo === "juego" && step === 1) input.value = 5;
      if (step === 2 && input.type === "search") input.value = "cafe";
      render();
    }
    find(".previous").addEventListener("click", () => move(-1));
    advance.addEventListener("click", () => {
      if (step === last) return choose(1 - mode);
      move(1);
    });
    render();
  }
})();

// A fixed answer passes the first case. The next input exposes it.
(() => {
  const demo = document.querySelector(".proof");
  if (!demo) return;
  const run = demo.querySelector("[data-run]");
  const version = demo.querySelector("[data-version]");
  const screen = demo.querySelector("[data-screen]");
  const message = demo.querySelector("p");
  let fixed = true;
  let attempt = 0;
  function render() {
    const a = attempt === 2 ? 7 : 2;
    const result = fixed ? 5 : a + 3;
    const label = fixed ? "A" : "B";
    const conclusion = !attempt ? "El agente dice «ya está»."
      : attempt === 1 ? "2 + 3 da 5. Cambia la entrada."
      : fixed ? "7 + 3 da 5. ¡Devuelve siempre 5!"
      : "7 + 3 da 10. Pasó los dos casos.";
    screen.textContent = attempt ? result : "";
    demo.querySelector("[data-shell]").style.opacity = attempt ? 0 : 1;
    demo.dataset.attempt = attempt;
    message.textContent = `0${attempt + 1} · Versión ${label} · ${conclusion}`;
    run.textContent = ["Probar 2 + 3 →", "Probar 7 + 3 →", "Reiniciar ↺"][attempt];
  }
  run.addEventListener("click", () => { attempt = (attempt + 1) % 3; render(); });
  version.addEventListener("click", () => { fixed = !fixed; render(); });
  render();
})();
