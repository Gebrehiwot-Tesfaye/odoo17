console.log("brand_slider.js geladen ✅");

(function () {
  "use strict";

  // Geschwindigkeit in px/s (fühlt sich meist gut an: 40–120)
  const SPEED_PX_S = 80;

  // Failsafe: nicht mehrfach initialisieren
  const tracks = new Set();

  // DOM ready helper
  function onReady(fn) {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", fn, { once: true });
    } else {
      fn();
    }
  }

  // Prüfen, ob Website-Editor aktiv ist
  function isEditorMode(el) {
    // Odoo markiert im Editor contenteditable-Container
    return !!el.closest("[contenteditable='true']");
  }

  // Warten, bis alle Bilder eines Elements geladen sind
  function waitImages(el) {
    const imgs = Array.from(el.querySelectorAll("img"));
    if (!imgs.length) return Promise.resolve();
    let pending = imgs.length;
    return new Promise((resolve) => {
      const check = () => (--pending === 0) && resolve();
      imgs.forEach((img) => {
        if (img.complete) return check();
        img.addEventListener("load", check, { once: true });
        img.addEventListener("error", check, { once: true });
      });
    });
  }

  // Breite der ersten N Kinder (Wrapper .brand-logo) ermitteln
  function widthOfFirstN(track, n) {
    let w = 0;
    const kids = track.children;
    for (let i = 0; i < n && i < kids.length; i++) {
      w += kids[i].getBoundingClientRect().width;
    }
    return w;
  }

  // Haupt-Setup je Track
  async function setup(track) {
    if (tracks.has(track)) return;
    if (isEditorMode(track)) {
      // Im Editor keine Duplizierung/Animation
      track.classList.add("is-ready");
      return;
    }

    // Ursprungsserie merken (einmalig)
    if (!track.dataset.marqueeUnit) {
      track.dataset.marqueeUnit = track.innerHTML.trim();
    }
    // Anzahl Items in der Ursprungsserie (wichtig für spätere Messungen)
    const tmp = document.createElement("div");
    tmp.innerHTML = track.dataset.marqueeUnit;
    const unitCount = tmp.children.length;

    // 1) Erstmal genau 2 Serien bauen (für Loop)
    track.innerHTML = track.dataset.marqueeUnit + track.dataset.marqueeUnit;

    // 2) Bilder abwarten
    await waitImages(track);

    // 3) Breite einer Serie messen
    let distance = widthOfFirstN(track, unitCount);

    // 4) Falls die Serie schmaler als der Viewport ist:
    //    Serie so vergrößern, dass EINE Serie >= Viewportbreite ist,
    //    danach wieder verdoppeln (2 Serien) => nahtlos & ohne Löcher.
    const vw = Math.max(window.innerWidth, 320);
    if (distance < vw) {
      const repeats = Math.max(2, Math.ceil(vw / Math.max(distance, 1)));
      let seriesHTML = "";
      for (let i = 0; i < repeats; i++) seriesHTML += track.dataset.marqueeUnit;
      track.innerHTML = seriesHTML + seriesHTML; // exakt 2 Serien
      await waitImages(track);
      distance = widthOfFirstN(track, unitCount * repeats);
    }

    // 5) Dauer & Shift (px) setzen – Animation läuft exakt eine Serienbreite
    const duration = Math.max(10, distance / SPEED_PX_S); // min 10s
    track.style.setProperty("--marquee-duration", duration + "s");
    track.style.setProperty("--marquee-shift", `-${Math.round(distance)}px`);

    // Visuell freigeben
    track.classList.add("is-ready");
    tracks.add(track);
  }

  // Alle vorhandenen Tracks initialisieren
  function initAll() {
    document.querySelectorAll(".s_brand_slider .slide-track").forEach(setup);
  }

  // Beobachter, falls Snippets/Tracks dynamisch ins DOM kommen
  const mo = new MutationObserver((muts) => {
    muts.forEach((m) => {
      m.addedNodes.forEach((node) => {
        if (!(node instanceof Element)) return;
        if (node.matches?.(".s_brand_slider .slide-track")) {
          setup(node);
        } else if (node.querySelectorAll) {
          node.querySelectorAll(".s_brand_slider .slide-track").forEach(setup);
        }
      });
    });
  });

  onReady(() => {
    initAll();
    mo.observe(document.documentElement, { childList: true, subtree: true });
  });

  // Auf Resize reagieren: Serie ggf. neu aufbauen, wenn Viewport größer wurde
  let rafId = null;
  window.addEventListener("resize", () => {
    if (rafId) return;
    rafId = requestAnimationFrame(async () => {
      for (const track of tracks) {
        // Reset, aber ursprüngliche Serie beibehalten
        track.classList.remove("is-ready");
        await setup(track);
      }
      rafId = null;
    });
  });
})();
