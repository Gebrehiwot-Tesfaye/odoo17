console.log("toggle_card.js geladen ✅");

document.addEventListener("click", function (ev) {
    const btn = ev.target.closest(".s_toggle_card .toggle-card");
    if (!btn) return; // nur reagieren, wenn es ein Toggle-Button ist

    ev.preventDefault();
    console.log("Button wurde geklickt:", btn);

    const card = btn.closest(".card");
    const front = card.querySelector(".card-front");
    const back = card.querySelector(".card-back");

    if (front && back) {
        front.classList.toggle("d-none");
        back.classList.toggle("d-none");

        btn.innerText = btn.innerText.trim() === "Mehr erfahren"
            ? "Zurück"
            : "Mehr erfahren";
    }
});
