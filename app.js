(function () {
  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var area = document.createElement("textarea");
      area.value = text;
      area.setAttribute("readonly", "");
      area.style.position = "fixed";
      area.style.left = "-9999px";
      document.body.appendChild(area);
      area.select();
      try {
        if (!document.execCommand("copy")) throw new Error("Copia rechazada");
        resolve();
      } catch (err) {
        reject(err);
      } finally {
        document.body.removeChild(area);
      }
    });
  }

  document.querySelectorAll("[data-copy]").forEach(function (button) {
    button.setAttribute("aria-live", "polite");
    var original = button.textContent;
    button.addEventListener("click", function () {
      var block = button.closest(".prompt");
      var pre = block && block.querySelector("pre");
      if (!pre) return;
      copyText(pre.textContent).then(function () {
        button.textContent = "Copiado";
        window.setTimeout(function () {
          button.textContent = original;
        }, 1400);
      }).catch(function () {
        button.textContent = "No se pudo copiar";
        window.setTimeout(function () {
          button.textContent = original;
        }, 1800);
      });
    });
  });
})();

(function () {
  const find = selector => document.querySelector(selector);
  const each = (selector, action) => document.querySelectorAll(selector).forEach(action);

  function openTopic() {
    const target = document.getElementById(location.hash.slice(1));
    if (!target) return;
    const section = target.closest(".topic");
    if (section) section.querySelector("details").open = true;
    target.scrollIntoView();
  }

  const menu = find(".toc details");
  if (menu) {
    document.addEventListener("click", event => {
      if (!event.target.closest(".toc summary")) menu.open = false;
    });
    menu.addEventListener("keydown", event => {
      if (event.key === "Escape") {
        menu.open = false;
        menu.querySelector("summary").focus();
      }
    });
    each('a[href^="#"]', link => link.addEventListener("click", () => {
      if (link.hash === location.hash) openTopic();
    }));
    window.addEventListener("hashchange", openTopic);
  }

  each(".quiz", quiz => {
    const answers = quiz.querySelectorAll("[data-answer]");
    answers.forEach(button => {
      button.onclick = () => {
        const correct = button.dataset.answer === "1";
        quiz.classList.toggle("retry", !correct);
        answers.forEach(answer => answer.setAttribute("aria-pressed", String(answer === button)));
        quiz.querySelector('[role="status"]').textContent = correct
          ? "¡Bien visto! Explica qué podría fallar antes de seguir."
          : "Revisa la consecuencia y vuelve a elegir.";
        quiz.querySelector("details").open = true;
      };
    });
  });

  if (find("[data-simulator]")) {
    find("[data-simulator]").hidden = false;
    const batches = [[["R1",4],["R1",4],["R2",6],["R1",5]], [["R1",4],["R2",4],["R3",3]]];
    const history = find("[data-simulator] ol");
    const step = find("[data-step]");
    const seen = new Map();
    let batch = 0, total, capped;
    function drawStock() {
      each("#lote .stock use", (box, i) => {
        const count = i < 10 ? capped : total;
        box.classList.toggle("counted", i % 10 < count);
      });
    }
    function reset() {
      seen.clear();
      total = capped = 0;
      drawStock();
      history.replaceChildren();
      step.disabled = false;
      find("[data-batch]").textContent = batches[batch].map(([id,n]) => id + " × " + n).join(" → ");
    }
    find("[data-reset]").onclick = reset;
    find("[data-rematch]").onclick = () => {
      batch = 1 - batch;
      reset();
    };
    step.onclick = () => {
      const rows = batches[batch];
      const [id, quantity] = rows[history.childElementCount];
      capped = Math.min(10, capped + quantity);
      let state;
      if (seen.has(id)) state = seen.get(id) === quantity ? "repetida" : "conflicto";
      else if (total + quantity > 10) state = "revisar excedente";
      else {
        state = "aceptada";
        seen.set(id, quantity);
        total += quantity;
      }
      const line = document.createElement("li");
      line.textContent = id + " · " + state + " · con tope " + capped + " · por folio " + total;
      history.append(line);
      drawStock();
      step.disabled = rows.length === history.childElementCount;
    };
    reset();
  }

  const picker = find("[data-project]");
  if (!picker) return;
  const projects = Array.from(picker.options, option => option.value);
  const key = "playbook.v2";
  const empty = () => ({version: 1, project: projects[0], logs: {}});
  const days = Array.from({length: 30}, (_, i) => "dia-" + String(i + 1).padStart(2, "0"));
  function validate(data) {
    if (data.version !== 1 || !projects.includes(data.project) ||
        !data.logs || typeof data.logs !== "object" || Array.isArray(data.logs)) throw Error();
    for (const [name, entry] of Object.entries(data.logs)) {
      const [project, id, extra] = name.split("/");
      if (extra !== undefined || !projects.includes(project) || !["reto", ...days].includes(id) ||
          !["Demostrado", "Bloqueado", "En curso"].includes(entry.state) ||
          typeof entry.proof !== "string" || !entry.proof.trim() || entry.proof.length > 300 ||
          typeof entry.next !== "string" || !entry.next.trim() || entry.next.length > 200) throw Error();
    }
    return data;
  }

  let data = empty();
  const warning = document.createElement("p");
  warning.setAttribute("role", "status");
  picker.closest(".switcher").after(warning);
  const unavailable = "No se pudo usar el almacenamiento local. Puedes practicar sin guardar.";
  try {
    const raw = localStorage.getItem(key);
    if (raw) data = validate(JSON.parse(raw));
  } catch {
    warning.textContent = unavailable;
  }
  function save(updated) {
    try {
      localStorage.setItem(key, JSON.stringify(updated));
      warning.textContent = "";
      data = updated;
      return true;
    } catch {
      warning.textContent = unavailable;
      return false;
    }
  }

  const form = find("[data-log]");
  const entry = id => data.logs[data.project + "/" + id];
  function render() {
    picker.value = data.project;
    find("[data-picker]").hidden = false;
    each("[data-mission]", card => card.hidden = card.dataset.mission !== data.project);
    const pending = days.find(id => entry(id)?.state !== "Demostrado");
    const done = days.filter(id => entry(id)?.state === "Demostrado").length;
    each("[data-resume]", link => {
      link.href = pending ? pending + ".html" : "plan.html";
      link.textContent = pending ? (done ? "Seguir · día " : "Día ") + Number(pending.slice(-2)) : "Plan completo";
    });
    each("[data-day]", item => item.textContent = entry(item.dataset.day)?.state || "");
    each("[data-count]", item => {
      item.hidden = false;
      item.textContent = done + " de 30 días demostrados" + (entry(pending)?.next ? " · " + entry(pending).next : "");
    });
    if (form) {
      form.hidden = false;
      const log = entry(form.dataset.log);
      form.querySelector("[data-name]").textContent = picker.selectedOptions[0].textContent;
      form.elements.proof.value = log?.proof || "";
      form.elements.next.value = log?.next || "";
      form.elements.state.value = log?.state || "En curso";
      form.querySelector("output").textContent = "";
    }
  }
  picker.onchange = () => {
    data.project = picker.value;
    save(data);
    render();
  };
  if (form) {
    form.onsubmit = event => {
      event.preventDefault();
      const log = Object.fromEntries(new FormData(form));
      const output = form.querySelector("output");
      if (!log.proof.trim() || !log.next.trim()) {
        output.textContent = "Escribe la evidencia y el siguiente paso.";
        return;
      }
      const logs = {...data.logs, [data.project + "/" + form.dataset.log]: log};
      const saved = save({...data, logs});
      if (saved) render();
      output.textContent = saved ? "Avance guardado en este navegador." : unavailable;
    };
  }
  const backup = find("[data-backup]");
  if (backup) {
    backup.hidden = false;
    const status = backup.querySelector('[role="status"]');
    find("[data-export]").onclick = () => {
      const a = document.createElement("a");
      a.href = URL.createObjectURL(new Blob([JSON.stringify(data)], {type: "application/json"}));
      a.download = "bitacora.json";
      a.click();
      setTimeout(() => URL.revokeObjectURL(a.href), 1000);
    };
    find("[data-import]").onchange = async event => {
      const file = event.target.files[0];
      if (!file) return;
      try {
        if (file.size > 1000000) throw Error();
        const restored = validate(JSON.parse(await file.text()));
        if (confirm("¿Reemplazar el avance de todos los proyectos con este respaldo?") && save(restored)) {
          render();
          status.textContent = "Bitácora recuperada.";
        }
      } catch {
        status.textContent = "Respaldo inválido. Tu avance sigue intacto.";
      } finally {
        event.target.value = "";
      }
    };
    find("[data-clear]").onclick = () => {
      if (confirm("¿Borrar la bitácora de todos los proyectos en este navegador?") && save(empty())) {
        render();
        status.textContent = "Bitácora borrada.";
      }
    };
  }
  render();
  openTopic();
  window.addEventListener("pageshow", event => {
    if (!event.persisted) return;
    try {
      const raw = localStorage.getItem(key);
      data = raw ? validate(JSON.parse(raw)) : empty();
      render();
    } catch {
      warning.textContent = unavailable;
    }
  });
})();
