const contents = document.querySelector(".toc");

document.addEventListener("click", event => {
  if (!contents.contains(event.target) || event.target.closest("a")) {
    contents.open = false;
  }
});
document.addEventListener("keydown", event => {
  if (event.key === "Escape" && contents.open) {
    contents.open = false;
    contents.querySelector("summary").focus();
  }
});
document.addEventListener("focusin", event => {
  if (!contents.contains(event.target)) contents.open = false;
});
