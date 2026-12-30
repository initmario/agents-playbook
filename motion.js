// Each part describes its displacement in the viewBox and its interval of travel.
const still = matchMedia("(prefers-reduced-motion: reduce)");
const clamp = x => Math.min(1, Math.max(0, x));

document.querySelectorAll(".stage").forEach(stage => {
  const parts = Array.from(stage.querySelectorAll("[data-move], [data-fade]"), node => {
    const [from, to] = (node.dataset.range || "0 1").split(" ").map(Number);
    const [x, y] = (node.dataset.move || "0 0").split(" ").map(Number);
    return progress => {
      const t = clamp((progress - from) / (to - from));
      if (x || y) node.setAttribute("transform", `translate(${x * t} ${y * t})`);
      if (node.hasAttribute("data-fade")) node.style.opacity = t;
    };
  });
  const readout = stage.querySelector("[data-readout]");
  const states = stage.dataset.states?.split("|");
  const action = stage.getAttribute("aria-label");
  let value = 0, target = 0, frame = 0, last = 0, visible = false;
  let preview = false, played = false, timer = 0, pinned = false;

  function paint() {
    parts.forEach(update => update(value));
    if (!readout) return;
    const label = states[value === 0 ? 0 : value === 1 ? 2 : 1];
    if (label !== readout.textContent) readout.textContent = label;
  }

  function tick(time) {
    const dt = Math.min((time - last) / 1000, 1 / 30);
    last = time;
    value += (target - value) * (1 - Math.exp(-dt / .19));
    if (Math.abs(target - value) < .005) value = target;
    paint();
    frame = value === target ? 0 : requestAnimationFrame(tick);
  }

  function go(next) {
    target = next;
    if (!visible || still.matches) {
      cancelAnimationFrame(frame);
      frame = 0;
      value = next;
      paint();
    } else if (!frame && target !== value) {
      last = performance.now();
      frame = requestAnimationFrame(tick);
    }
  }

  function reset() {
    clearTimeout(timer);
    pinned = preview = false;
    stage.setAttribute("aria-label", action);
    go(0);
  }

  // A single hands-free demonstration. Pressing keeps the result in view.
  new IntersectionObserver(entries => {
    visible = entries.at(-1).intersectionRatio >= .3;
    if (!visible) {
      clearTimeout(timer);
      preview = false;
      go(pinned ? 1 : 0);
    } else if (!played && !still.matches) {
      played = true;
      timer = setTimeout(() => {
        go(1);
        timer = setTimeout(reset, 1850);
      }, 1600);
    }
  }, { threshold: .3 }).observe(stage);

  stage.addEventListener("pointerenter", e => {
    if (e.pointerType !== "mouse" || still.matches || pinned) return;
    clearTimeout(timer);
    preview = played = true;
    go(1);
  });
  stage.addEventListener("pointerleave", () => {
    if (preview && !pinned) reset();
  });
  stage.addEventListener("click", () => {
    if (pinned) return reset();
    clearTimeout(timer);
    played = pinned = true;
    stage.setAttribute("aria-label", states ? states[2] + ". Reiniciar" : "Reiniciar ilustración");
    go(1);
  });
  stage.addEventListener("keydown", e => {
    if (e.key === "Escape") reset();
  });
  still.addEventListener("change", () => {
    clearTimeout(timer);
    go(pinned ? 1 : 0);
  });
  paint();
});
