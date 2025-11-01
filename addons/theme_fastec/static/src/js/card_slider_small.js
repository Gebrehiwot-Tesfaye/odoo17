console.log("card_slider_small.js geladen ✅");

document.addEventListener("click", function (ev) {
  const nextBtn = ev.target.closest(".s_card_slider_small .slider-next");
  const prevBtn = ev.target.closest(".s_card_slider_small .slider-prev");
  if (!nextBtn && !prevBtn) return;

  const slider = (nextBtn || prevBtn).closest(".s_card_slider_small");
  const wrapper = slider.querySelector(".slider-wrapper-small");
  const cards = wrapper.querySelectorAll(".slider-card-small");
  if (!cards.length) return;

  let index = parseInt(wrapper.dataset.index || "0");

  // Breite einer Card
  const cardWidth = cards[0].getBoundingClientRect().width;

  // Sichtbare Anzahl
  const containerWidth = slider.querySelector(".col-lg-6").getBoundingClientRect().width;
  const visibleCount = window.innerWidth < 768 ? 1 : 2;

  const maxIndex = cards.length - visibleCount;

  if (nextBtn) {
    index = Math.min(index + visibleCount, maxIndex);
  } else {
    index = Math.max(index - visibleCount, 0);
  }

  wrapper.dataset.index = index;
  wrapper.style.transform = `translateX(-${index * cardWidth}px)`;

  console.log("[small slider update]", { index, cardWidth, visibleCount, maxIndex });
});
