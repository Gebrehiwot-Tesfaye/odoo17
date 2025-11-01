console.log("fastec_search.js geladen ✅");

(function () {
  "use strict";

  function toggleSearch(wrapper) {
    const bar = wrapper.querySelector(".fastec-searchbar");
    if (!bar) return;

    bar.classList.toggle("d-none");
    if (!bar.classList.contains("d-none")) {
      const input = bar.querySelector("input");
      if (input) input.focus();
    }
  }

  function setup(wrapper) {
    if (wrapper.closest("[contenteditable='true']")) return;
    if (wrapper.dataset.searchReady === "1") return;

    const toggle = wrapper.querySelector(".fastec-search-toggle");
    if (toggle) {
      toggle.addEventListener("click", (ev) => {
        ev.preventDefault();
        ev.stopPropagation();
        toggleSearch(wrapper);
      });
    }

    const form = wrapper.querySelector("#fastec-search-form");
    if (form) {
      form.addEventListener("submit", (ev) => {
        ev.preventDefault();
        const q = form.querySelector("input").value.trim();
        if (q) {
          window.location.href = "/website/search?search=" + encodeURIComponent(q);
        }
      });
    }

    wrapper.dataset.searchReady = "1";
  }

  document.querySelectorAll(".fastec-search-wrapper").forEach(setup);
})();
