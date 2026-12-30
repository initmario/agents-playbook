// Load in the head so a saved preference applies before the first paint.
(() => {
  const key = "agents-playbook-theme";
  const root = document.documentElement;
  const modes = [
    ["system", "Usar tema del sistema", '<rect x="2" y="4" width="20" height="14" rx="2"/><path d="M12 18v3m-4 0h8"/>'],
    ["light", "Tema claro", '<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.4 1.4m11.2 11.2L19 19M5 19l1.4-1.4M17.6 6.4 19 5"/>'],
    ["dark", "Tema oscuro", '<path d="M20.8 14A9 9 0 0 1 10 3.2 9 9 0 1 0 20.8 14Z"/>'],
  ];

  function apply(mode) {
    root.dataset.theme = mode === "light" || mode === "dark" ? mode : "system";
    document.querySelectorAll("[data-mode]").forEach(button => {
      button.setAttribute("aria-pressed", button.dataset.mode === root.dataset.theme);
    });
  }

  try { apply(localStorage.getItem(key)); } catch { apply("system"); }
  window.addEventListener("storage", event => {
    if (event.key === key || event.key === null) apply(event.newValue);
  });

  document.addEventListener("DOMContentLoaded", () => {
    const picker = document.querySelector(".theme-picker");
    picker.setAttribute("role", "group");
    picker.setAttribute("aria-label", "Tema de color");
    for (const [mode, label, icon] of modes) {
      const button = document.createElement("button");
      button.type = "button";
      button.dataset.mode = mode;
      button.title = label;
      button.setAttribute("aria-label", label);
      button.setAttribute("aria-pressed", mode === root.dataset.theme);
      button.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true">${icon}</svg>`;
      button.addEventListener("click", () => {
        apply(mode);
        try {
          if (mode === "system") localStorage.removeItem(key);
          else localStorage.setItem(key, mode);
        } catch { /* The selection still works when storage is blocked. */ }
      });
      picker.append(button);
    }
  });
})();
