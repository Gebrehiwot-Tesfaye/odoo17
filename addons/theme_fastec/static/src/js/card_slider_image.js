console.log("card_slider_image.js geladen ✅");

document.addEventListener("click", function (ev) {
  const nextBtn = ev.target.closest(".s_card_slider_image .slider-next");
  const prevBtn = ev.target.closest(".s_card_slider_image .slider-prev");
  if (!nextBtn && !prevBtn) return;

  const slider = (nextBtn || prevBtn).closest(".s_card_slider_image");
  const wrapper = slider.querySelector(".slider-wrapper");
  const cards = wrapper.querySelectorAll(".slider-card");
  if (!cards.length) return; // keine Cards -> Abbruch

  let index = parseFloat(wrapper.dataset.index || "0"); // halbe Schritte erlaubt

  // Breite einer Card (inkl. Margin)
  const style = window.getComputedStyle(cards[0]);
  const marginRight = parseFloat(style.marginRight) || 0;
  const cardWidth = cards[0].getBoundingClientRect().width + marginRight;

  // maxIndex = Anzahl Karten - sichtbar
  const containerWidth = slider.querySelector(".col-10").getBoundingClientRect().width;
  const visibleCount = Math.floor(containerWidth / cardWidth);
  const maxIndex = cards.length - visibleCount;

  if (nextBtn) {
    if (index === 0) {
      index = 0.5; // erster Klick: halber Schritt
    } else {
      index = Math.min(index + 1, maxIndex);
    }
  } else {
    if (index === 0.5) {
      index = 0; // zurück auf Start
    } else {
      index = Math.max(index - 1, 0);
    }
  }

  wrapper.dataset.index = index;
  wrapper.style.transform = `translateX(-${index * cardWidth}px)`;

  console.log("[update]", { index, cardWidth, visibleCount, maxIndex });
});


// 🔽 Ergänzung: Responsive Berechnung bei Resize
window.addEventListener("resize", () => {
  document.querySelectorAll(".s_card_slider_image .slider-wrapper").forEach(wrapper => {
    const slider = wrapper.closest(".s_card_slider_image");
    const cards = wrapper.querySelectorAll(".slider-card");
    if (!cards.length) return;

    const style = window.getComputedStyle(cards[0]);
    const marginRight = parseFloat(style.marginRight) || 0;
    const cardWidth = cards[0].getBoundingClientRect().width + marginRight;

    const containerWidth = slider.querySelector(".col-10").getBoundingClientRect().width;
    const visibleCount = Math.floor(containerWidth / cardWidth);
    const maxIndex = cards.length - visibleCount;

    console.log("[resize update]", { cardWidth, visibleCount, maxIndex });
  });
});
