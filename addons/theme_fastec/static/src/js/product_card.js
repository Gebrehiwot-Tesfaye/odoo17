console.log("s_product_card.js geladen ✅");

document.addEventListener("click", function (ev) {
    const btn = ev.target.closest(".s_product_card .toggle-card");
    if (!btn) return; // nur reagieren, wenn es ein Toggle-Button in s_product_card ist

    ev.preventDefault();
    console.log("Button wurde geklickt:", btn);

    const cardWrapper = btn.closest(".card-wrapper");
    const row = cardWrapper.closest(".row");
    const customCard = cardWrapper.querySelector(".custom-card");

    if (!cardWrapper || !customCard) {
        console.warn("❌ Card nicht gefunden");
        return;
    }

    // prüfen, ob schon expandiert
    if (cardWrapper.classList.contains("expanded-col")) {
        console.log("Card wieder klein machen");
        cardWrapper.classList.remove("expanded-col", "col-lg-12");
        cardWrapper.classList.add("col-lg-6");
        customCard.classList.remove("expanded");
        btn.innerText = "Mehr erfahren";
    } else {
        console.log("Card expandieren und andere schließen");

        // andere Cards zurücksetzen
        row.querySelectorAll(".card-wrapper").forEach((c) => {
            c.classList.remove("expanded-col", "col-lg-12");
            c.classList.add("col-lg-6");
            const cc = c.querySelector(".custom-card");
            if (cc) cc.classList.remove("expanded");
            const otherBtn = c.querySelector(".toggle-card");
            if (otherBtn) otherBtn.innerText = "Mehr erfahren";
        });

        // aktuelle expandieren
        cardWrapper.classList.remove("col-lg-6");
        cardWrapper.classList.add("expanded-col", "col-lg-12");
        customCard.classList.add("expanded");
        btn.innerText = "Weniger anzeigen";
    }
});
