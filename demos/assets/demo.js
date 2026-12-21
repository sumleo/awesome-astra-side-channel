// Shared helpers for the demo scenes.
//
// Each scene draws itself as a pure function of time: one GSAP tween
// runs a clock from 0 to the scene's length and calls the scene's
// draw(t) on every frame. Seeking to any time gives the same picture.
(function () {
  // The language is the project's one variable ("lang": en, zh or es), set
  // from the Variables panel or with render --variables '{"lang":"zh"}'.
  // Read when the first scene sets up, once the runtime has the values.
  var lang = null;
  function language() {
    if (lang === null) {
      var vars = {};
      try { vars = window.__hyperframes.getVariables() || {}; } catch (e) {}
      lang = /^(zh|es)/i.test(vars.lang || "") ? vars.lang.slice(0, 2).toLowerCase() : "en";
      document.documentElement.lang = lang === "zh" ? "zh-Hans" : lang;
    }
    return lang;
  }

  function clamp(x) { return x < 0 ? 0 : x > 1 ? 1 : x; }
  // Progress of t through [a, b], clamped to 0..1.
  function seg(t, a, b) { return clamp((t - a) / (b - a)); }
  function lerp(a, b, k) { return a + (b - a) * k; }
  var ease = {
    out: function (k) { return 1 - Math.pow(1 - k, 3); },
    inOut: function (k) { return k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; },
    back: function (k) { var c = 1.70158; return 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); },
  };
  // A small seeded generator, so "random" motion is the same every render.
  function rng(seed) {
    var a = seed >>> 0;
    return function () {
      a = (a + 0x6D2B79F5) >>> 0;
      var x = Math.imul(a ^ (a >>> 15), 1 | a);
      x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x;
      return ((x ^ (x >>> 14)) >>> 0) / 4294967296;
    };
  }

  var ICONS = {
    ok: '<svg viewBox="0 0 16 16"><path d="M3 8.6l3.1 3.1L13 4.6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    miss: '<svg viewBox="0 0 16 16"><path d="M4 4l8 8M12 4l-8 8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>',
  };

  // Put the page language into a scene: translated copy lives next to the
  // English in data-zh and data-es, and [data-icon] placeholders get their SVG.
  function setup(id) {
    var el = document.getElementById(id);
    if (!el) return null;
    el.querySelectorAll("[data-icon]").forEach(function (node) {
      node.insertAdjacentHTML("afterbegin", ICONS[node.getAttribute("data-icon")] || "");
    });
    var attr = "data-" + language();
    if (lang !== "en") {
      el.querySelectorAll("[" + attr + "]").forEach(function (node) {
        var icon = node.querySelector(":scope > svg");
        node.textContent = node.getAttribute(attr);
        if (icon) node.insertBefore(icon, node.firstChild);
      });
    }
    return el;
  }

  // Fade-and-rise for the answer bubble.
  function rise(el, k) {
    var e = ease.back(k);
    el.style.opacity = clamp(k * 3);
    el.style.transform = "translateY(" + ((1 - e) * 22).toFixed(2) + "px) scale(" + (0.94 + 0.06 * e).toFixed(4) + ")";
  }

  // Run draw(t) from one paused timeline and register it for the renderer.
  function play(id, seconds, draw) {
    var clock = { t: 0 };
    var tl = gsap.timeline({ paused: true });
    tl.to(clock, { t: seconds, duration: seconds, ease: "none", onUpdate: function () { draw(clock.t); } }, 0);
    draw(0);
    window.__timelines[id] = tl;
    return tl;
  }

  window.DEMO = { language: language, clamp: clamp, seg: seg, lerp: lerp, ease: ease, rng: rng, setup: setup, rise: rise, play: play };
})();
