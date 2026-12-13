(() => {
  "use strict";
  const dialog = document.getElementById("newsletter-dialog");
  const link = document.getElementById("newsletter-link");
  if (!dialog || !link || typeof dialog.showModal !== "function") return;

  const key = "newsletter-last-shown";
  const interval = 30 * 24 * 60 * 60 * 1000;
  let shownInPage = false;
  let timer;
  const frame = dialog.querySelector("iframe");
  const closeButton = dialog.querySelector(".newsletter__close");

  function recentlyShown() {
    try {
      const last = Number(localStorage.getItem(key));
      return last > 0 && Date.now() - last < interval;
    } catch {
      return true;
    }
  }

  function show() {
    clearTimeout(timer);
    if (dialog.open) return;
    if (!frame.hasAttribute("src")) frame.src = frame.dataset.src;
    dialog.showModal();
    shownInPage = true;
    try {
      localStorage.setItem(key, String(Date.now()));
    } catch {
      // The manual link still works when storage is disabled.
    }
  }

  link.addEventListener("click", (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey || event.button !== 0) return;
    event.preventDefault();
    show();
  });
  closeButton.addEventListener("click", () => dialog.close());
  dialog.addEventListener("click", (event) => {
    if (event.target === dialog) {
      const rect = dialog.getBoundingClientRect();
      if (event.clientX < rect.left || event.clientX > rect.right ||
          event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
    }
  });
  timer = setTimeout(() => {
    if (!shownInPage && !recentlyShown() && !document.hidden) show();
  }, 5000);
})();
