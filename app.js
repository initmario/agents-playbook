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
        document.execCommand("copy");
        resolve();
      } catch (err) {
        reject(err);
      } finally {
        document.body.removeChild(area);
      }
    });
  }

  document.querySelectorAll("[data-copy]").forEach(function (button) {
    button.addEventListener("click", function () {
      var block = button.closest(".prompt");
      var pre = block && block.querySelector("pre");
      if (!pre) return;
      var original = button.textContent;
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
