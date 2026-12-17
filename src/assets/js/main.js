// SEMTA — small, dependency-free behaviour: hero slider, mobile menu, contact form.
(function () {
  "use strict";
  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Hero slider: dots, auto-advance every 6s, pauses on hover/focus or when the tab is hidden.
  document.querySelectorAll("[data-slider]").forEach(function (wrap) {
    var track = wrap.querySelector(".slider");
    var slides = Array.prototype.slice.call(track.children);
    var dots = Array.prototype.slice.call(wrap.querySelectorAll(".slider-nav button"));
    var current = 0, timer = null, paused = false;

    function show(i) {
      current = (i + slides.length) % slides.length;
      track.scrollTo({ left: slides[current].offsetLeft - track.offsetLeft, behavior: reduceMotion ? "auto" : "smooth" });
      mark(current);
    }
    function mark(i) {
      dots.forEach(function (d, n) { d.setAttribute("aria-current", n === i ? "true" : "false"); });
    }
    dots.forEach(function (d, n) { d.addEventListener("click", function () { show(n); restart(); }); });

    // Keep dots in sync when the user swipes.
    var raf = 0;
    track.addEventListener("scroll", function () {
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(function () {
        var i = Math.round(track.scrollLeft / track.clientWidth);
        if (i !== current) { current = i; mark(i); }
      });
    }, { passive: true });

    function restart() {
      clearInterval(timer);
      if (reduceMotion) return;
      timer = setInterval(function () { if (!paused && !document.hidden) show(current + 1); }, 6000);
    }
    ["mouseenter", "focusin"].forEach(function (e) { wrap.addEventListener(e, function () { paused = true; }); });
    ["mouseleave", "focusout"].forEach(function (e) { wrap.addEventListener(e, function () { paused = false; }); });
    mark(0);
    restart();
  });

  // Mobile menu: lock page scroll while open, close on link click or Escape.
  var toggle = document.getElementById("nav-toggle");
  if (toggle) {
    var sync = function () { document.body.classList.toggle("nav-open", toggle.checked); };
    toggle.addEventListener("change", sync);
    document.querySelectorAll(".nav-links a").forEach(function (a) {
      a.addEventListener("click", function () { toggle.checked = false; sync(); });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && toggle.checked) { toggle.checked = false; sync(); }
    });
  }

  // Contact form: there is no server, so compose an e-mail in the visitor's mail app.
  var form = document.querySelector("[data-mailto-form]");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var f = form.elements;
      var subject = "[" + f.topic.value + "] " + f.name.value;
      var body = f.message.value + "\n\n--\n" + f.name.value +
        (f.org.value ? "\n" + f.org.value : "") +
        "\n" + f.email.value + (f.phone.value ? "\n" + f.phone.value : "");
      window.location.href = "mailto:" + form.getAttribute("data-mailto-form") +
        "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
    });
  }
})();
