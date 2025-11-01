console.log("fastec_mobile.js geladen ✅");

// Menü öffnen/schließen
document.addEventListener("click", function (e) {
  const burger = e.target.closest(".fastec-burger");
  if (burger) {
    const menu = document.querySelector(".fastec-mobile-menu");
    menu?.classList.toggle("active");
    burger.classList.toggle("open");
  }

  // Submenu-Toggle
  const toggle = e.target.closest(".submenu-toggle");
  if (toggle) {
    const parent = toggle.closest(".has-submenu");
    parent?.classList.toggle("open");
  }

  // Menü-Links schließen Navigation (außer Submenus)
  if (e.target.closest(".fastec-mobile-menu a") && !e.target.closest(".has-submenu")) {
    const menu = document.querySelector(".fastec-mobile-menu");
    const burgerBtn = document.querySelector(".fastec-burger");
    menu?.classList.remove("active");
    burgerBtn?.classList.remove("open");
  }
});
