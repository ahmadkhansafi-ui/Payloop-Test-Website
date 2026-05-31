/* Payloop — landing page interactions (vanilla, no deps) */
(function () {
  "use strict";

  /* 0. Screenshot mode (?only=N or ?measure=1) — isolates one section so a
        headless browser can capture it cleanly. No effect on normal viewing. */
  var inShotsMode = (function shotsMode() {
    var q = new URLSearchParams(location.search);
    var only = q.get("only");
    var measure = q.get("measure");
    if (only === null && !measure) return false;

    var IDS = ["s1","s2","s3","s4","s5","s6","s7","s8","s9","s10","s11","s12","s13"];
    document.documentElement.style.scrollBehavior = "auto";
    document.querySelectorAll(".nav, .mobile-menu").forEach(function (e) { e.style.display = "none"; });

    function isolate(id) {
      document.querySelectorAll("main > section, footer.footer, #cta").forEach(function (e) {
        e.style.display = "none";
      });
      var t = document.getElementById(id);
      if (!t) return 0;
      t.style.display = "";
      if (id === "s1") t.style.paddingTop = "56px"; // drop the nav-offset padding for a tight crop
      // paint any overscan area in the section's own background so it blends
      var bg = getComputedStyle(t).backgroundColor;
      document.body.style.background = (bg && bg !== "rgba(0, 0, 0, 0)") ? bg : "#FFF6EE";
      void t.offsetHeight; // force reflow
      // the section's own box height — independent of viewport size
      return Math.ceil(t.getBoundingClientRect().height);
    }

    if (measure) {
      var out = {};
      IDS.forEach(function (id) { out[id] = isolate(id); });
      document.title = "PLMEAS=" + JSON.stringify(out) + "=ENDPLMEAS";
    } else {
      var h = isolate("s" + only);
      document.title = "PLH=" + h + "=ENDPLH";
    }
    return true;
  })();
  // in shot mode, skip the normal nav/menu handlers
  if (inShotsMode) return;

  /* 1. Sticky nav: solid background after scrolling past the hero top */
  var nav = document.getElementById("nav");
  function onScroll() {
    if (!nav) return;
    nav.classList.toggle("scrolled", window.scrollY > 24);
  }
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  /* 2. Mobile menu toggle */
  var burger = document.getElementById("burger");
  if (burger) {
    burger.addEventListener("click", function () {
      var open = document.body.classList.toggle("menu-open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
      burger.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    });
    // close the menu when a link inside it is tapped
    var mm = document.getElementById("mobileMenu");
    if (mm) {
      mm.addEventListener("click", function (e) {
        if (e.target.closest("a")) {
          document.body.classList.remove("menu-open");
          burger.setAttribute("aria-expanded", "false");
        }
      });
    }
    // close on Escape
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && document.body.classList.contains("menu-open")) {
        document.body.classList.remove("menu-open");
        burger.setAttribute("aria-expanded", "false");
      }
    });
  }

  /* 3. Footer accordions (only active at mobile width via CSS) + FAQ accordions */
  document.querySelectorAll(".footer-col .acc-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      // accordion behavior only matters on mobile; harmless on desktop
      btn.parentElement.classList.toggle("open");
    });
  });

  /* 4. FAQ accordion (used on pricing page; safe no-op elsewhere) */
  document.querySelectorAll("[data-faq] .faq-q").forEach(function (q) {
    q.addEventListener("click", function () {
      var item = q.closest(".faq-item");
      var isOpen = item.classList.contains("open");
      // close siblings for a clean single-open accordion
      var group = q.closest("[data-faq]");
      group.querySelectorAll(".faq-item.open").forEach(function (el) {
        if (el !== item) el.classList.remove("open");
      });
      item.classList.toggle("open", !isOpen);
      q.setAttribute("aria-expanded", !isOpen ? "true" : "false");
    });
  });

  /* 5. Animated hero gradient: Safari blur fallback + interactive pointer-follow.
        Ported from the BackgroundGradientAnimation React component (useEffect/mousemove)
        into a single rAF lerp loop. Honors prefers-reduced-motion. */
  (function heroGradient() {
    var wrap = document.querySelector(".hero-gradients");
    if (!wrap) return;

    // Safari can't composite the SVG goo filter cleanly — fall back to a plain blur.
    if (/^((?!chrome|android).)*safari/i.test(navigator.userAgent)) {
      wrap.classList.add("is-safari");
    }

    var pointer = document.getElementById("heroInteractive");
    var hero = document.querySelector(".hero");
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (!pointer || !hero || reduce) return; // keep it still for reduced-motion users

    var curX = 0, curY = 0, tgX = 0, tgY = 0;
    function move() {
      curX += (tgX - curX) / 20; // ease toward the cursor (matches the original /20 lerp)
      curY += (tgY - curY) / 20;
      pointer.style.transform = "translate(" + Math.round(curX) + "px, " + Math.round(curY) + "px)";
      requestAnimationFrame(move);
    }
    hero.addEventListener("mousemove", function (e) {
      var rect = wrap.getBoundingClientRect();
      tgX = e.clientX - rect.left;
      tgY = e.clientY - rect.top;
    });
    requestAnimationFrame(move);
  })();
})();
