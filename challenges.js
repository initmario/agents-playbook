// Show the choice, let the reader predict, then move the token to the outcome.
for (const example of document.querySelectorAll(".micro")) {
  const options = [...example.querySelectorAll("[data-option]")];
  const reveal = example.querySelector(".reveal");
  const step = example.querySelector(".decision span");
  const messages = example.querySelectorAll(".consequence p");
  let selected = null;
  function paint(result) {
    const phase = !selected ? 1 : result ? 3 : 2;
    const visible = result ? options.indexOf(selected) + 1 : 0;
    step.textContent = "0" + phase + " / 03";
    options.forEach(option => option.setAttribute("aria-pressed", option === selected));
    example.dataset.route = result ? selected.dataset.option : "";
    messages[0].textContent = selected ? "¿Qué esperas que ocurra?" : "Elige una acción y predice qué pasará.";
    messages.forEach((message, i) => { message.hidden = i !== visible; });
    reveal.hidden = !selected;
    reveal.textContent = result ? "Reiniciar ↺" : "Ver resultado →";
  }
  for (const option of options) {
    option.addEventListener("click", () => {
      selected = option;
      paint(false);
    });
  }
  reveal.addEventListener("click", () => {
    if (example.dataset.route) {
      selected = null;
      paint(false);
      options[0].focus({preventScroll: true});
    } else {
      paint(true);
    }
  });
}

for (const quiz of document.querySelectorAll(".quiz")) {
  for (const choice of quiz.querySelectorAll("[data-answer]")) {
    choice.addEventListener("click", () => {
      quiz.dataset.route = choice.dataset.answer === "1" ? "2" : "0";
    });
  }
}

// One entrance per visible drawing, without timers or a continuous scroll handler.
if ("IntersectionObserver" in window && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
  const reveal = new IntersectionObserver((entries, observer) => {
    for (const { target, isIntersecting } of entries) {
      if (!isIntersecting) continue;
      observer.unobserve(target);
      target.classList.add("visible-figure");
    }
  }, { threshold: .18 });
  document.querySelectorAll(".scene svg, .routes").forEach(svg => reveal.observe(svg));
}
